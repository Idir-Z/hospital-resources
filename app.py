"""
Hospital Resource Management System - Web Interface
Built with Flask and Owlready2 for ontology interaction
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from owlready2 import *
import datetime
import os

app = Flask(__name__)

# Global ontology reference
onto = None
onto_path = None

def load_ontology(filepath):
    """Load the OWL ontology file"""
    global onto, onto_path
    onto_path = filepath
    onto = get_ontology(f"file://{filepath}").load()
    return onto

def sync_reasoner():
    """Run the reasoner to infer new knowledge"""
    try:
        with onto:
            sync_reasoner_pellet(infer_property_values=True, infer_data_property_values=True)
        return True
    except Exception as e:
        print(f"Reasoner error: {e}")
        return False

# ============================================
# ROUTE: Home Dashboard
# ============================================
@app.route('/')
def index():
    """Main dashboard showing hospital status"""
    if onto is None:
        return render_template('./setup.html')
    
    stats = get_hospital_stats()
    alerts = get_active_alerts()
    
    return render_template('dashboard.html', stats=stats, alerts=alerts)

# ============================================
# ROUTE: Setup/Load Ontology
# ============================================
@app.route('/setup', methods=['GET', 'POST'])
def setup():
    """Setup page to load ontology"""
    if request.method == 'POST':
        filepath = request.form.get('filepath')
        if os.path.exists(filepath):
            try:
                load_ontology(filepath)
                return redirect(url_for('index'))
            except Exception as e:
                return render_template('setup.html', error=f"Error loading ontology: {e}")
        else:
            return render_template('setup.html', error="File not found")
    
    return render_template('setup.html')

# ============================================
# ROUTE: Patient Admission
# ============================================
@app.route('/admit-patient', methods=['GET', 'POST'])
def admit_patient():
    """Patient admission form and processing"""
    if request.method == 'POST':
        try:
            # Extract form data
            patient_id = request.form.get('patient_id')
            patient_name = request.form.get('patient_name')
            age = int(request.form.get('age'))
            emergency_type = request.form.get('emergency_type')
            emergency_level = int(request.form.get('emergency_level'))
            department = request.form.get('department')
            
            # Create patient instance
            patient = onto.Patient(patient_id)
            patient.patientName = [patient_name]
            patient.age = [age]
            patient.admissionTime = [datetime.datetime.now().isoformat()]
            patient.isAssigned = [False]
            
            # Create emergency instance
            emergency_id = f"Emergency_{patient_id}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            # Create appropriate emergency type
            if emergency_type == 'Cardiac':
                emergency = onto.CardiacEmergency(emergency_id)
            elif emergency_type == 'Neurological':
                emergency = onto.NeurologicalEmergency(emergency_id)
            elif emergency_type == 'Surgical':
                emergency = onto.SurgicalEmergency(emergency_id)
            else:
                emergency = onto.GeneralEmergency(emergency_id)
            
            emergency.emergencyLevel = [emergency_level]
            emergency.emergencyType = [emergency_type]
            
            # Link patient to emergency
            patient.hasEmergency = [emergency]
            
            # Link patient to department if specified
            if department:
                dept_instances = list(onto.search(type=onto.Department, departmentName=department))
                if dept_instances:
                    patient.belongsToDepartment = [dept_instances[0]]
            
            # Save ontology
            onto.save()
            
            # Run reasoner to trigger assignment rules
            sync_reasoner()
            
            # Check if patient was assigned
            assigned_doctor = None
            if patient.assignedTo:
                assigned_doctor = patient.assignedTo[0]
            
            return render_template('admission_success.html', 
                                 patient=patient, 
                                 emergency=emergency,
                                 assigned_doctor=assigned_doctor)
        
        except Exception as e:
            return render_template('admit_patient.html', 
                                 error=f"Error admitting patient: {e}",
                                 departments=get_departments())
    
    return render_template('admit_patient.html', departments=get_departments())

# ============================================
# ROUTE: Search Eligible Doctors
# ============================================
@app.route('/search-doctors', methods=['GET', 'POST'])
def search_doctors():
    """Search for eligible doctors based on criteria"""
    results = []
    
    if request.method == 'POST':
        specialization = request.form.get('specialization')
        department = request.form.get('department')
        only_available = request.form.get('only_available') == 'on'
        only_senior = request.form.get('only_senior') == 'on'
        
        # Build search criteria
        search_criteria = {'type': onto.Doctor}
        
        # Get all doctors
        doctors = list(onto.search(**search_criteria))
        
        # Apply filters
        for doctor in doctors:
            # Check specialization
            if specialization and specialization != 'All':
                spec_class = getattr(onto, specialization, None)
                if spec_class and not isinstance(doctor, spec_class):
                    continue
            
            # Check department
            if department and department != 'All':
                if not doctor.worksIn or doctor.worksIn[0].departmentName[0] != department:
                    continue
            
            # Check availability
            if only_available:
                if not doctor.isAvailable or not doctor.isAvailable[0]:
                    continue
                if not doctor.isOnDuty or not doctor.isOnDuty[0]:
                    continue
            
            # Check senior status
            if only_senior:
                if not isinstance(doctor, onto.SeniorDoctor):
                    continue
            
            # Add to results
            results.append(doctor)
    
    return render_template('search_doctors.html', 
                         doctors=results, 
                         departments=get_departments())

# ============================================
# ROUTE: Hospital Status
# ============================================
@app.route('/status')
def hospital_status():
    """View current hospital status"""
    stats = get_detailed_status()
    return render_template('hospital_status.html', stats=stats)

# ============================================
# ROUTE: Reports
# ============================================
@app.route('/reports')
def reports():
    """Generate various reports"""
    report_type = request.args.get('type', 'summary')
    
    if report_type == 'admissions':
        data = get_admissions_report()
    elif report_type == 'doctors':
        data = get_doctor_workload_report()
    elif report_type == 'departments':
        data = get_department_utilization_report()
    elif report_type == 'equipment':
        data = get_equipment_usage_report()
    else:
        data = get_summary_report()
    
    return render_template('reports.html', report_type=report_type, data=data)

# ============================================
# ROUTE: Alerts
# ============================================
@app.route('/alerts')
def alerts():
    """View all active alerts"""
    active_alerts = get_all_alerts()
    return render_template('alerts.html', alerts=active_alerts)

# ============================================
# API: Get Doctor Details
# ============================================
@app.route('/api/doctor/<doctor_id>')
def api_doctor_details(doctor_id):
    """API endpoint to get doctor details"""
    doctor = onto.search_one(iri=f"*{doctor_id}")
    if doctor:
        return jsonify(format_doctor(doctor))
    return jsonify({'error': 'Doctor not found'}), 404

# ============================================
# API: Get Department Details
# ============================================
@app.route('/api/department/<dept_name>')
def api_department_details(dept_name):
    """API endpoint to get department details"""
    dept = onto.search_one(type=onto.Department, departmentName=dept_name)
    if dept:
        return jsonify(format_department(dept))
    return jsonify({'error': 'Department not found'}), 404

# ============================================
# Helper Functions
# ============================================

def get_hospital_stats():
    """Get overall hospital statistics"""
    if onto is None:
        return {}
    
    return {
        'total_patients': len(list(onto.Patient.instances())),
        'admitted_patients': len(list(onto.AdmittedPatient.instances())),
        'assigned_patients': len(list(onto.AssignedPatient.instances())),
        'total_doctors': len(list(onto.Doctor.instances())),
        'available_doctors': len(list(onto.AvailableDoctor.instances())),
        'overworked_doctors': len(list(onto.OverworkedDoctor.instances())),
        'total_departments': len(list(onto.Department.instances())),
        'overloaded_departments': len(list(onto.OverloadedDepartment.instances())),
        'total_alerts': len(get_active_alerts())
    }

def get_active_alerts():
    """Get list of active alerts"""
    alerts = []
    
    # Doctor overload alerts
    for doctor in onto.OverworkedDoctor.instances():
        alerts.append({
            'type': 'Doctor Overload',
            'severity': 'High',
            'message': f"Dr. {doctor.doctorName[0] if doctor.doctorName else doctor.name} is overworked",
            'timestamp': datetime.datetime.now().isoformat()
        })
    
    # Department overload alerts
    for dept in onto.OverloadedDepartment.instances():
        alerts.append({
            'type': 'Department Overload',
            'severity': 'Critical',
            'message': f"{dept.departmentName[0] if dept.departmentName else dept.name} is overloaded",
            'timestamp': datetime.datetime.now().isoformat()
        })
    
    # Equipment shortage alerts
    for equipment in onto.MedicalEquipment.instances():
        if equipment.numberAvailable and equipment.numberAvailable[0] == 0:
            alerts.append({
                'type': 'Equipment Shortage',
                'severity': 'High',
                'message': f"{equipment.equipmentName[0] if equipment.equipmentName else equipment.name} unavailable",
                'timestamp': datetime.datetime.now().isoformat()
            })
    
    # Room shortage alerts
    for dept in onto.Department.instances():
        if dept.availableBeds and dept.availableBeds[0] == 0:
            alerts.append({
                'type': 'Room Shortage',
                'severity': 'Critical',
                'message': f"No available beds in {dept.departmentName[0] if dept.departmentName else dept.name}",
                'timestamp': datetime.datetime.now().isoformat()
            })
    
    return alerts

def get_departments():
    """Get list of all departments"""
    if onto is None:
        return []
    
    departments = []
    for dept in onto.Department.instances():
        dept_name = dept.departmentName[0] if dept.departmentName else dept.name
        departments.append(dept_name)
    
    return departments

def get_detailed_status():
    """Get detailed hospital status"""
    status = {
        'departments': [],
        'doctors': [],
        'equipment': [],
        'rooms': []
    }
    
    # Department status
    for dept in onto.Department.instances():
        status['departments'].append({
            'name': dept.departmentName[0] if dept.departmentName else dept.name,
            'current_load': dept.currentPatientLoad[0] if dept.currentPatientLoad else 0,
            'max_capacity': dept.maxCapacity[0] if dept.maxCapacity else 0,
            'available_beds': dept.availableBeds[0] if dept.availableBeds else 0,
            'is_overloaded': isinstance(dept, onto.OverloadedDepartment)
        })
    
    # Doctor status
    for doctor in onto.Doctor.instances():
        status['doctors'].append({
            'name': doctor.doctorName[0] if doctor.doctorName else doctor.name,
            'specialization': type(doctor).__name__,
            'current_patients': doctor.currentPatients[0] if doctor.currentPatients else 0,
            'max_patients': doctor.maxPatients[0] if doctor.maxPatients else 0,
            'is_available': doctor.isAvailable[0] if doctor.isAvailable else False,
            'is_on_duty': doctor.isOnDuty[0] if doctor.isOnDuty else False,
            'department': doctor.worksIn[0].departmentName[0] if doctor.worksIn and doctor.worksIn[0].departmentName else 'N/A'
        })
    
    # Equipment status
    for equipment in onto.MedicalEquipment.instances():
        status['equipment'].append({
            'name': equipment.equipmentName[0] if equipment.equipmentName else equipment.name,
            'type': type(equipment).__name__,
            'available': equipment.numberAvailable[0] if equipment.numberAvailable else 0,
            'total': equipment.totalNumber[0] if equipment.totalNumber else 0,
            'is_operational': equipment.isOperational[0] if equipment.isOperational else False
        })
    
    # Room status
    for room in onto.Room.instances():
        status['rooms'].append({
            'number': room.roomNumber[0] if room.roomNumber else room.name,
            'type': type(room).__name__,
            'capacity': room.bedCapacity[0] if room.bedCapacity else 1,
            'is_occupied': room.isOccupied[0] if room.isOccupied else False
        })
    
    return status

def get_admissions_report():
    """Generate admissions report"""
    patients = []
    for patient in onto.Patient.instances():
        patients.append({
            'id': patient.patientID[0] if patient.patientID else patient.name,
            'name': patient.patientName[0] if patient.patientName else 'N/A',
            'age': patient.age[0] if patient.age else 'N/A',
            'admission_time': patient.admissionTime[0] if patient.admissionTime else 'N/A',
            'emergency_type': patient.hasEmergency[0].emergencyType[0] if patient.hasEmergency and patient.hasEmergency[0].emergencyType else 'N/A',
            'emergency_level': patient.hasEmergency[0].emergencyLevel[0] if patient.hasEmergency and patient.hasEmergency[0].emergencyLevel else 'N/A',
            'assigned_doctor': patient.assignedTo[0].doctorName[0] if patient.assignedTo and patient.assignedTo[0].doctorName else 'Not Assigned'
        })
    return patients

def get_doctor_workload_report():
    """Generate doctor workload report"""
    doctors = []
    for doctor in onto.Doctor.instances():
        doctors.append({
            'name': doctor.doctorName[0] if doctor.doctorName else doctor.name,
            'specialization': type(doctor).__name__,
            'current_patients': doctor.currentPatients[0] if doctor.currentPatients else 0,
            'max_patients': doctor.maxPatients[0] if doctor.maxPatients else 0,
            'utilization': f"{(doctor.currentPatients[0] / doctor.maxPatients[0] * 100):.1f}%" if doctor.currentPatients and doctor.maxPatients else '0%',
            'experience_years': doctor.experienceYears[0] if doctor.experienceYears else 'N/A',
            'is_senior': isinstance(doctor, onto.SeniorDoctor)
        })
    return doctors

def get_department_utilization_report():
    """Generate department utilization report"""
    departments = []
    for dept in onto.Department.instances():
        departments.append({
            'name': dept.departmentName[0] if dept.departmentName else dept.name,
            'current_load': dept.currentPatientLoad[0] if dept.currentPatientLoad else 0,
            'max_capacity': dept.maxCapacity[0] if dept.maxCapacity else 0,
            'utilization': f"{(dept.currentPatientLoad[0] / dept.maxCapacity[0] * 100):.1f}%" if dept.currentPatientLoad and dept.maxCapacity else '0%',
            'available_beds': dept.availableBeds[0] if dept.availableBeds else 0,
            'is_overloaded': isinstance(dept, onto.OverloadedDepartment)
        })
    return departments

def get_equipment_usage_report():
    """Generate equipment usage report"""
    equipment_list = []
    for equipment in onto.MedicalEquipment.instances():
        total = equipment.totalNumber[0] if equipment.totalNumber else 0
        available = equipment.numberAvailable[0] if equipment.numberAvailable else 0
        in_use = total - available
        
        equipment_list.append({
            'name': equipment.equipmentName[0] if equipment.equipmentName else equipment.name,
            'type': type(equipment).__name__,
            'total': total,
            'in_use': in_use,
            'available': available,
            'utilization': f"{(in_use / total * 100):.1f}%" if total > 0 else '0%'
        })
    return equipment_list

def get_summary_report():
    """Generate summary report"""
    return {
        'stats': get_hospital_stats(),
        'alerts': get_active_alerts()
    }

def get_all_alerts():
    """Get all alerts with full details"""
    return get_active_alerts()

def format_doctor(doctor):
    """Format doctor object for API response"""
    return {
        'id': doctor.name,
        'name': doctor.doctorName[0] if doctor.doctorName else doctor.name,
        'specialization': type(doctor).__name__,
        'current_patients': doctor.currentPatients[0] if doctor.currentPatients else 0,
        'max_patients': doctor.maxPatients[0] if doctor.maxPatients else 0,
        'is_available': doctor.isAvailable[0] if doctor.isAvailable else False,
        'is_on_duty': doctor.isOnDuty[0] if doctor.isOnDuty else False,
        'experience_years': doctor.experienceYears[0] if doctor.experienceYears else 0,
        'department': doctor.worksIn[0].departmentName[0] if doctor.worksIn and doctor.worksIn[0].departmentName else None
    }

def format_department(dept):
    """Format department object for API response"""
    return {
        'name': dept.departmentName[0] if dept.departmentName else dept.name,
        'current_load': dept.currentPatientLoad[0] if dept.currentPatientLoad else 0,
        'max_capacity': dept.maxCapacity[0] if dept.maxCapacity else 0,
        'available_beds': dept.availableBeds[0] if dept.availableBeds else 0,
        'is_overloaded': isinstance(dept, onto.OverloadedDepartment)
    }

# ============================================
# Main Entry Point
# ============================================
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
