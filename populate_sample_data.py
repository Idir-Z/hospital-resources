"""
Sample Data Population Script for Hospital Resource Management Ontology

This script creates realistic sample data including:
- 5 Departments
- 15 Doctors across specializations
- Medical equipment
- Rooms
- Sample patients

Run this script to populate your ontology with test data for demonstration.
"""

from owlready2 import *
import sys

def populate_sample_data(ontology_path):
    """Populate the ontology with comprehensive sample data"""
    
    print("Loading ontology...")
    try:
        onto = get_ontology(f"file://{ontology_path}").load()
    except Exception as e:
        print(f"❌ Failed to load ontology: {e}")
        raise
    
    with onto:
        print("\n=== Creating Departments ===")
        
        # Emergency Department
        emergency_dept = onto.EmergencyDepartment("EmergencyDept")
        emergency_dept.departmentName = ["Emergency"]
        emergency_dept.currentPatientLoad = [15]
        emergency_dept.maxCapacity = [30]
        emergency_dept.availableBeds = [15]
        print("✓ Created Emergency Department")
        
        # Cardiology Department
        cardiology_dept = onto.CardiologyDepartment("CardiologyDept")
        cardiology_dept.departmentName = ["Cardiology"]
        cardiology_dept.currentPatientLoad = [8]
        cardiology_dept.maxCapacity = [20]
        cardiology_dept.availableBeds = [12]
        print("✓ Created Cardiology Department")
        
        # Neurology Department
        neurology_dept = onto.NeurologyDepartment("NeurologyDept")
        neurology_dept.departmentName = ["Neurology"]
        neurology_dept.currentPatientLoad = [6]
        neurology_dept.maxCapacity = [15]
        neurology_dept.availableBeds = [9]
        print("✓ Created Neurology Department")
        
        # Surgery Department
        surgery_dept = onto.SurgeryDepartment("SurgeryDept")
        surgery_dept.departmentName = ["Surgery"]
        surgery_dept.currentPatientLoad = [10]
        surgery_dept.maxCapacity = [25]
        surgery_dept.availableBeds = [15]
        print("✓ Created Surgery Department")
        
        # ICU
        icu = onto.ICU("ICU_Department")
        icu.departmentName = ["Intensive Care Unit"]
        icu.currentPatientLoad = [12]
        icu.maxCapacity = [15]
        icu.availableBeds = [3]
        print("✓ Created ICU")
        
        print("\n=== Creating Medical Equipment ===")
        
        # ECG Machines
        ecg1 = onto.ECG("ECG_001")
        ecg1.equipmentName = ["ECG Machine 1"]
        ecg1.numberAvailable = [2]
        ecg1.totalNumber = [3]
        ecg1.isOperational = [True]
        
        ecg2 = onto.ECG("ECG_002")
        ecg2.equipmentName = ["ECG Machine 2"]
        ecg2.numberAvailable = [1]
        ecg2.totalNumber = [2]
        ecg2.isOperational = [True]
        print("✓ Created ECG machines")
        
        # MRI Machines
        mri1 = onto.MRI("MRI_001")
        mri1.equipmentName = ["MRI Scanner 1"]
        mri1.numberAvailable = [1]
        mri1.totalNumber = [2]
        mri1.isOperational = [True]
        
        mri2 = onto.MRI("MRI_002")
        mri2.equipmentName = ["MRI Scanner 2"]
        mri2.numberAvailable = [1]
        mri2.totalNumber = [1]
        mri2.isOperational = [True]
        print("✓ Created MRI machines")
        
        # Defibrillators
        defib1 = onto.Defibrillator("Defib_001")
        defib1.equipmentName = ["Defibrillator 1"]
        defib1.numberAvailable = [3]
        defib1.totalNumber = [5]
        defib1.isOperational = [True]
        print("✓ Created Defibrillators")
        
        # Ventilators
        vent1 = onto.Ventilator("Vent_001")
        vent1.equipmentName = ["Ventilator 1"]
        vent1.numberAvailable = [2]
        vent1.totalNumber = [4]
        vent1.isOperational = [True]
        
        vent2 = onto.Ventilator("Vent_002")
        vent2.equipmentName = ["Ventilator 2"]
        vent2.numberAvailable = [1]
        vent2.totalNumber = [3]
        vent2.isOperational = [True]
        print("✓ Created Ventilators")
        
        # Link equipment to departments
        cardiology_dept.hasEquipment = [ecg1, ecg2, defib1]
        neurology_dept.hasEquipment = [mri1, mri2]
        surgery_dept.hasEquipment = [vent1, vent2]
        emergency_dept.hasEquipment = [ecg1, defib1]
        icu.hasEquipment = [vent1, vent2, ecg2]
        
        print("\n=== Creating Doctors ===")
        
        # Cardiologists
        dr_smith = onto.Cardiologist("Dr_Smith")
        dr_smith.doctorID = ["DOC001"]
        dr_smith.doctorName = ["Dr. John Smith"]
        dr_smith.experienceYears = [15]
        dr_smith.currentPatients = [3]
        dr_smith.maxPatients = [8]
        dr_smith.isAvailable = [True]
        dr_smith.isOnDuty = [True]
        dr_smith.currentShiftType = ["Day"]
        dr_smith.worksIn = [cardiology_dept]
        print("✓ Created Dr. Smith (Senior Cardiologist)")
        
        dr_jones = onto.Cardiologist("Dr_Jones")
        dr_jones.doctorID = ["DOC002"]
        dr_jones.doctorName = ["Dr. Sarah Jones"]
        dr_jones.experienceYears = [8]
        dr_jones.currentPatients = [5]
        dr_jones.maxPatients = [7]
        dr_jones.isAvailable = [True]
        dr_jones.isOnDuty = [True]
        dr_jones.currentShiftType = ["Day"]
        dr_jones.worksIn = [cardiology_dept]
        print("✓ Created Dr. Jones (Junior Cardiologist)")
        
        dr_wilson = onto.Cardiologist("Dr_Wilson")
        dr_wilson.doctorID = ["DOC003"]
        dr_wilson.doctorName = ["Dr. Michael Wilson"]
        dr_wilson.experienceYears = [12]
        dr_wilson.currentPatients = [2]
        dr_wilson.maxPatients = [8]
        dr_wilson.isAvailable = [True]
        dr_wilson.isOnDuty = [True]
        dr_wilson.currentShiftType = ["Day"]
        dr_wilson.worksIn = [cardiology_dept]
        print("✓ Created Dr. Wilson (Senior Cardiologist)")
        
        # Neurologists
        dr_brown = onto.Neurologist("Dr_Brown")
        dr_brown.doctorID = ["DOC004"]
        dr_brown.doctorName = ["Dr. Emily Brown"]
        dr_brown.experienceYears = [18]
        dr_brown.currentPatients = [4]
        dr_brown.maxPatients = [7]
        dr_brown.isAvailable = [True]
        dr_brown.isOnDuty = [True]
        dr_brown.currentShiftType = ["Day"]
        dr_brown.worksIn = [neurology_dept]
        print("✓ Created Dr. Brown (Senior Neurologist)")
        
        dr_taylor = onto.Neurologist("Dr_Taylor")
        dr_taylor.doctorID = ["DOC005"]
        dr_taylor.doctorName = ["Dr. Robert Taylor"]
        dr_taylor.experienceYears = [6]
        dr_taylor.currentPatients = [2]
        dr_taylor.maxPatients = [6]
        dr_taylor.isAvailable = [True]
        dr_taylor.isOnDuty = [True]
        dr_taylor.currentShiftType = ["Day"]
        dr_taylor.worksIn = [neurology_dept]
        print("✓ Created Dr. Taylor (Junior Neurologist)")
        
        dr_anderson = onto.Neurologist("Dr_Anderson")
        dr_anderson.doctorID = ["DOC006"]
        dr_anderson.doctorName = ["Dr. Lisa Anderson"]
        dr_anderson.experienceYears = [14]
        dr_anderson.currentPatients = [0]
        dr_anderson.maxPatients = [7]
        dr_anderson.isAvailable = [True]
        dr_anderson.isOnDuty = [True]
        dr_anderson.currentShiftType = ["Day"]
        dr_anderson.worksIn = [neurology_dept]
        print("✓ Created Dr. Anderson (Senior Neurologist)")
        
        # Surgeons
        dr_martinez = onto.Surgeon("Dr_Martinez")
        dr_martinez.doctorID = ["DOC007"]
        dr_martinez.doctorName = ["Dr. Carlos Martinez"]
        dr_martinez.experienceYears = [20]
        dr_martinez.currentPatients = [3]
        dr_martinez.maxPatients = [6]
        dr_martinez.isAvailable = [True]
        dr_martinez.isOnDuty = [True]
        dr_martinez.currentShiftType = ["Day"]
        dr_martinez.worksIn = [surgery_dept]
        print("✓ Created Dr. Martinez (Senior Surgeon)")
        
        dr_garcia = onto.Surgeon("Dr_Garcia")
        dr_garcia.doctorID = ["DOC008"]
        dr_garcia.doctorName = ["Dr. Maria Garcia"]
        dr_garcia.experienceYears = [11]
        dr_garcia.currentPatients = [4]
        dr_garcia.maxPatients = [7]
        dr_garcia.isAvailable = [True]
        dr_garcia.isOnDuty = [True]
        dr_garcia.currentShiftType = ["Day"]
        dr_garcia.worksIn = [surgery_dept]
        print("✓ Created Dr. Garcia (Senior Surgeon)")
        
        dr_lee = onto.Surgeon("Dr_Lee")
        dr_lee.doctorID = ["DOC009"]
        dr_lee.doctorName = ["Dr. David Lee"]
        dr_lee.experienceYears = [7]
        dr_lee.currentPatients = [3]
        dr_lee.maxPatients = [6]
        dr_lee.isAvailable = [True]
        dr_lee.isOnDuty = [True]
        dr_lee.currentShiftType = ["Day"]
        dr_lee.worksIn = [surgery_dept]
        print("✓ Created Dr. Lee (Junior Surgeon)")
        
        # General Practitioners
        dr_white = onto.GeneralPractitioner("Dr_White")
        dr_white.doctorID = ["DOC010"]
        dr_white.doctorName = ["Dr. Jennifer White"]
        dr_white.experienceYears = [9]
        dr_white.currentPatients = [6]
        dr_white.maxPatients = [10]
        dr_white.isAvailable = [True]
        dr_white.isOnDuty = [True]
        dr_white.currentShiftType = ["Day"]
        dr_white.worksIn = [emergency_dept]
        print("✓ Created Dr. White (Junior GP)")
        
        dr_harris = onto.GeneralPractitioner("Dr_Harris")
        dr_harris.doctorID = ["DOC011"]
        dr_harris.doctorName = ["Dr. Thomas Harris"]
        dr_harris.experienceYears = [13]
        dr_harris.currentPatients = [7]
        dr_harris.maxPatients = [10]
        dr_harris.isAvailable = [True]
        dr_harris.isOnDuty = [True]
        dr_harris.currentShiftType = ["Day"]
        dr_harris.worksIn = [emergency_dept]
        print("✓ Created Dr. Harris (Senior GP)")
        
        dr_clark = onto.GeneralPractitioner("Dr_Clark")
        dr_clark.doctorID = ["DOC012"]
        dr_clark.doctorName = ["Dr. Amanda Clark"]
        dr_clark.experienceYears = [5]
        dr_clark.currentPatients = [2]
        dr_clark.maxPatients = [8]
        dr_clark.isAvailable = [True]
        dr_clark.isOnDuty = [True]
        dr_clark.currentShiftType = ["Day"]
        dr_clark.worksIn = [emergency_dept]
        print("✓ Created Dr. Clark (Junior GP)")
        
        # Night shift doctors (unavailable)
        dr_night1 = onto.Cardiologist("Dr_Night_Cardio")
        dr_night1.doctorID = ["DOC013"]
        dr_night1.doctorName = ["Dr. Night Cardiologist"]
        dr_night1.experienceYears = [10]
        dr_night1.currentPatients = [0]
        dr_night1.maxPatients = [8]
        dr_night1.isAvailable = [False]
        dr_night1.isOnDuty = [False]
        dr_night1.currentShiftType = ["Night"]
        dr_night1.worksIn = [cardiology_dept]
        print("✓ Created Dr. Night (Off Duty)")
        
        dr_night2 = onto.Surgeon("Dr_Night_Surgeon")
        dr_night2.doctorID = ["DOC014"]
        dr_night2.doctorName = ["Dr. Night Surgeon"]
        dr_night2.experienceYears = [16]
        dr_night2.currentPatients = [0]
        dr_night2.maxPatients = [7]
        dr_night2.isAvailable = [False]
        dr_night2.isOnDuty = [False]
        dr_night2.currentShiftType = ["Night"]
        dr_night2.worksIn = [surgery_dept]
        print("✓ Created Dr. Night Surgeon (Off Duty)")
        
        # Overworked doctor (at capacity)
        dr_busy = onto.Cardiologist("Dr_Busy")
        dr_busy.doctorID = ["DOC015"]
        dr_busy.doctorName = ["Dr. Busy Cardiologist"]
        dr_busy.experienceYears = [12]
        dr_busy.currentPatients = [8]
        dr_busy.maxPatients = [8]
        dr_busy.isAvailable = [False]
        dr_busy.isOnDuty = [True]
        dr_busy.currentShiftType = ["Day"]
        dr_busy.worksIn = [cardiology_dept]
        print("✓ Created Dr. Busy (At Capacity)")
        
        print("\n=== Creating Rooms ===")
        
        # ICU Rooms
        for i in range(1, 11):
            room = onto.ICURoom(f"ICU_Room_{i}")
            room.roomNumber = [f"ICU-{i:02d}"]
            room.bedCapacity = [1]
            room.isOccupied = [i <= 7]  # First 7 occupied
            icu.hasRoom = icu.hasRoom + [room] if hasattr(icu, 'hasRoom') else [room]
        print("✓ Created 10 ICU rooms (7 occupied)")
        
        # Private Rooms
        for i in range(1, 16):
            room = onto.PrivateRoom(f"Private_Room_{i}")
            room.roomNumber = [f"PVT-{i:02d}"]
            room.bedCapacity = [1]
            room.isOccupied = [i <= 10]  # First 10 occupied
        print("✓ Created 15 private rooms (10 occupied)")
        
        # Shared Rooms
        for i in range(1, 21):
            room = onto.SharedRoom(f"Shared_Room_{i}")
            room.roomNumber = [f"SHR-{i:02d}"]
            room.bedCapacity = [4]
            room.isOccupied = [i <= 15]  # First 15 occupied
        print("✓ Created 20 shared rooms (15 occupied)")
        
        # Operating Rooms
        for i in range(1, 6):
            room = onto.OperatingRoom(f"OR_{i}")
            room.roomNumber = [f"OR-{i}"]
            room.bedCapacity = [1]
            room.isOccupied = [i <= 2]  # 2 in use
            surgery_dept.hasRoom = surgery_dept.hasRoom + [room] if hasattr(surgery_dept, 'hasRoom') else [room]
        print("✓ Created 5 operating rooms (2 in use)")
        
        print("\n=== Creating Sample Patients ===")
        
        # Patient 1: Critical Cardiac Emergency
        patient1 = onto.Patient("Patient_001")
        patient1.patientID = ["PAT001"]
        patient1.patientName = ["Alice Johnson"]
        patient1.age = [68]
        patient1.isAssigned = [False]
        
        emergency1 = onto.CardiacEmergency("Emergency_001")
        emergency1.emergencyLevel = [5]
        emergency1.emergencyType = ["Cardiac"]
        emergency1.emergencyDescription = ["Severe chest pain, suspected heart attack"]
        
        patient1.hasEmergency = [emergency1]
        patient1.belongsToDepartment = [cardiology_dept]
        print("✓ Created Critical Cardiac Patient (Level 5)")
        
        # Patient 2: Moderate Neurological Emergency
        patient2 = onto.Patient("Patient_002")
        patient2.patientID = ["PAT002"]
        patient2.patientName = ["Bob Smith"]
        patient2.age = [45]
        patient2.isAssigned = [False]
        
        emergency2 = onto.NeurologicalEmergency("Emergency_002")
        emergency2.emergencyLevel = [3]
        emergency2.emergencyType = ["Neurological"]
        emergency2.emergencyDescription = ["Severe headache and dizziness"]
        
        patient2.hasEmergency = [emergency2]
        patient2.belongsToDepartment = [neurology_dept]
        print("✓ Created Moderate Neurological Patient (Level 3)")
        
        # Patient 3: High Surgical Emergency
        patient3 = onto.Patient("Patient_003")
        patient3.patientID = ["PAT003"]
        patient3.patientName = ["Carol White"]
        patient3.age = [32]
        patient3.isAssigned = [False]
        
        emergency3 = onto.SurgicalEmergency("Emergency_003")
        emergency3.emergencyLevel = [4]
        emergency3.emergencyType = ["Surgical"]
        emergency3.emergencyDescription = ["Acute appendicitis"]
        
        patient3.hasEmergency = [emergency3]
        patient3.belongsToDepartment = [surgery_dept]
        print("✓ Created High Surgical Patient (Level 4)")
        
        # Save ontology
        print("\n=== Saving Ontology ===")
        try:
            onto.save()
            print("✓ Ontology saved successfully")
        except Exception as e:
            print(f"⚠ Warning: Could not save ontology: {e}")
            print("  You may need to save manually in Protégé")
        
        print("\n=== Running Reasoner ===")
        try:
            sync_reasoner_pellet(infer_property_values=True, infer_data_property_values=True)
            print("✓ Reasoner completed successfully")
            
            # Display inferred classifications
            print("\n=== Inferred Classifications ===")
            print(f"Senior Doctors: {len(list(onto.SeniorDoctor.instances()))}")
            print(f"Junior Doctors: {len(list(onto.JuniorDoctor.instances()))}")
            print(f"Available Doctors: {len(list(onto.AvailableDoctor.instances()))}")
            print(f"Eligible Doctors: {len(list(onto.EligibleDoctor.instances()))}")
            print(f"Overworked Doctors: {len(list(onto.OverworkedDoctor.instances()))}")
            print(f"Overloaded Departments: {len(list(onto.OverloadedDepartment.instances()))}")
            
        except Exception as e:
            print(f"⚠ Warning: Reasoner encountered issues: {e}")
            print("  This is normal if some rules require specific conditions not yet met")
        
        print("\n" + "="*60)
        print("✓ SAMPLE DATA POPULATION COMPLETE!")
        print("="*60)
        print("\nSummary:")
        print(f"  - 5 Departments created")
        print(f"  - 15 Doctors created (mix of specializations and experience)")
        print(f"  - Medical equipment distributed across departments")
        print(f"  - 50+ rooms created (ICU, private, shared, operating)")
        print(f"  - 3 sample patients with different emergencies")
        print("\nYou can now:")
        print("  1. Run the web interface: python app.py")
        print("  2. Open http://localhost:5000 in your browser")
        print("  3. Try admitting new patients")
        print("  4. View hospital status and reports")
        print("  5. Present the system!")

if __name__ == "__main__":
    # Get ontology path from command line or use default
    if len(sys.argv) > 1:
        ontology_path = sys.argv[1]
    else:
        ontology_path = "/home/claude/hospital_ontology_project/enhanced_hospital_ontology.owl"
    
    print("="*60)
    print("HOSPITAL ONTOLOGY - SAMPLE DATA POPULATION")
    print("="*60)
    print(f"\nOntology Path: {ontology_path}\n")
    
    try:
        populate_sample_data(ontology_path)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\nMake sure:")
        print("  1. The ontology file path is correct")
        print("  2. Owlready2 is installed: pip install owlready2")
        print("  3. You have write permissions to the file")
        sys.exit(1)
