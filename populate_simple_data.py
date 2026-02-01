"""
Simple Sample Data Population Script for Hospital Resource Management Ontology

This script creates basic sample data to get you started quickly.
It focuses on essential data without complex reasoning.
"""

from owlready2 import *
import sys
import os

def populate_simple_data(ontology_path):
    """Populate with essential sample data"""
    
    print("="*60)
    print("Loading ontology...")
    print("="*60)
    
    # Load ontology
    onto = get_ontology(f"file://{ontology_path}").load()
    
    print("\nOntology loaded successfully!")
    print(f"Ontology IRI: {onto.base_iri}")
    
    with onto:
        print("\n" + "="*60)
        print("CREATING DEPARTMENTS")
        print("="*60)
        
        # Create departments with unique names
        emergency_dept = onto.EmergencyDepartment("Emergency_Dept")
        emergency_dept.departmentName = ["Emergency"]
        emergency_dept.currentPatientLoad = [15]
        emergency_dept.maxCapacity = [30]
        emergency_dept.availableBeds = [15]
        print("✓ Emergency Department")
        
        cardio_dept = onto.CardiologyDepartment("Cardiology_Dept")
        cardio_dept.departmentName = ["Cardiology"]
        cardio_dept.currentPatientLoad = [8]
        cardio_dept.maxCapacity = [20]
        cardio_dept.availableBeds = [12]
        print("✓ Cardiology Department")
        
        neuro_dept = onto.NeurologyDepartment("Neurology_Dept")
        neuro_dept.departmentName = ["Neurology"]
        neuro_dept.currentPatientLoad = [6]
        neuro_dept.maxCapacity = [15]
        neuro_dept.availableBeds = [9]
        print("✓ Neurology Department")
        
        surgery_dept = onto.SurgeryDepartment("Surgery_Dept")
        surgery_dept.departmentName = ["Surgery"]
        surgery_dept.currentPatientLoad = [10]
        surgery_dept.maxCapacity = [25]
        surgery_dept.availableBeds = [15]
        print("✓ Surgery Department")
        
        icu_dept = onto.ICU("ICU_Dept")
        icu_dept.departmentName = ["Intensive Care Unit"]
        icu_dept.currentPatientLoad = [12]
        icu_dept.maxCapacity = [15]
        icu_dept.availableBeds = [3]
        print("✓ ICU Department")
        
        print("\n" + "="*60)
        print("CREATING EQUIPMENT")
        print("="*60)
        
        # ECG Machines
        ecg1 = onto.ECG("ECG_Machine_1")
        ecg1.equipmentName = ["ECG Machine 1"]
        ecg1.numberAvailable = [2]
        ecg1.totalNumber = [3]
        ecg1.isOperational = [True]
        print("✓ ECG Machine 1")
        
        ecg2 = onto.ECG("ECG_Machine_2")
        ecg2.equipmentName = ["ECG Machine 2"]
        ecg2.numberAvailable = [1]
        ecg2.totalNumber = [2]
        ecg2.isOperational = [True]
        print("✓ ECG Machine 2")
        
        # MRI Machines
        mri1 = onto.MRI("MRI_Scanner_1")
        mri1.equipmentName = ["MRI Scanner 1"]
        mri1.numberAvailable = [1]
        mri1.totalNumber = [2]
        mri1.isOperational = [True]
        print("✓ MRI Scanner 1")
        
        mri2 = onto.MRI("MRI_Scanner_2")
        mri2.equipmentName = ["MRI Scanner 2"]
        mri2.numberAvailable = [1]
        mri2.totalNumber = [1]
        mri2.isOperational = [True]
        print("✓ MRI Scanner 2")
        
        # Defibrillators
        defib1 = onto.Defibrillator("Defibrillator_1")
        defib1.equipmentName = ["Defibrillator 1"]
        defib1.numberAvailable = [3]
        defib1.totalNumber = [5]
        defib1.isOperational = [True]
        print("✓ Defibrillator 1")
        
        # Ventilators
        vent1 = onto.Ventilator("Ventilator_1")
        vent1.equipmentName = ["Ventilator 1"]
        vent1.numberAvailable = [2]
        vent1.totalNumber = [4]
        vent1.isOperational = [True]
        print("✓ Ventilator 1")
        
        vent2 = onto.Ventilator("Ventilator_2")
        vent2.equipmentName = ["Ventilator 2"]
        vent2.numberAvailable = [1]
        vent2.totalNumber = [3]
        vent2.isOperational = [True]
        print("✓ Ventilator 2")
        
        # Link equipment to departments
        cardio_dept.hasEquipment = [ecg1, ecg2, defib1]
        neuro_dept.hasEquipment = [mri1, mri2]
        surgery_dept.hasEquipment = [vent1, vent2]
        emergency_dept.hasEquipment = [ecg1, defib1]
        icu_dept.hasEquipment = [vent1, vent2, ecg2]
        print("\n✓ Equipment linked to departments")
        
        print("\n" + "="*60)
        print("CREATING DOCTORS")
        print("="*60)
        
        # Senior Cardiologist
        dr_smith = onto.Cardiologist("DrSmith")
        dr_smith.doctorID = ["DOC001"]
        dr_smith.doctorName = ["Dr. John Smith"]
        dr_smith.experienceYears = [15]
        dr_smith.currentPatients = [3]
        dr_smith.maxPatients = [8]
        dr_smith.isAvailable = [True]
        dr_smith.isOnDuty = [True]
        dr_smith.currentShiftType = ["Day"]
        dr_smith.worksIn = [cardio_dept]
        print("✓ Dr. John Smith (Senior Cardiologist)")
        
        # Junior Cardiologist
        dr_jones = onto.Cardiologist("DrJones")
        dr_jones.doctorID = ["DOC002"]
        dr_jones.doctorName = ["Dr. Sarah Jones"]
        dr_jones.experienceYears = [8]
        dr_jones.currentPatients = [5]
        dr_jones.maxPatients = [7]
        dr_jones.isAvailable = [True]
        dr_jones.isOnDuty = [True]
        dr_jones.currentShiftType = ["Day"]
        dr_jones.worksIn = [cardio_dept]
        print("✓ Dr. Sarah Jones (Junior Cardiologist)")
        
        # Senior Cardiologist #2
        dr_wilson = onto.Cardiologist("DrWilson")
        dr_wilson.doctorID = ["DOC003"]
        dr_wilson.doctorName = ["Dr. Michael Wilson"]
        dr_wilson.experienceYears = [12]
        dr_wilson.currentPatients = [2]
        dr_wilson.maxPatients = [8]
        dr_wilson.isAvailable = [True]
        dr_wilson.isOnDuty = [True]
        dr_wilson.currentShiftType = ["Day"]
        dr_wilson.worksIn = [cardio_dept]
        print("✓ Dr. Michael Wilson (Senior Cardiologist)")
        
        # Senior Neurologist
        dr_brown = onto.Neurologist("DrBrown")
        dr_brown.doctorID = ["DOC004"]
        dr_brown.doctorName = ["Dr. Emily Brown"]
        dr_brown.experienceYears = [18]
        dr_brown.currentPatients = [4]
        dr_brown.maxPatients = [7]
        dr_brown.isAvailable = [True]
        dr_brown.isOnDuty = [True]
        dr_brown.currentShiftType = ["Day"]
        dr_brown.worksIn = [neuro_dept]
        print("✓ Dr. Emily Brown (Senior Neurologist)")
        
        # Junior Neurologist
        dr_taylor = onto.Neurologist("DrTaylor")
        dr_taylor.doctorID = ["DOC005"]
        dr_taylor.doctorName = ["Dr. Robert Taylor"]
        dr_taylor.experienceYears = [6]
        dr_taylor.currentPatients = [2]
        dr_taylor.maxPatients = [6]
        dr_taylor.isAvailable = [True]
        dr_taylor.isOnDuty = [True]
        dr_taylor.currentShiftType = ["Day"]
        dr_taylor.worksIn = [neuro_dept]
        print("✓ Dr. Robert Taylor (Junior Neurologist)")
        
        # Senior Neurologist #2
        dr_anderson = onto.Neurologist("DrAnderson")
        dr_anderson.doctorID = ["DOC006"]
        dr_anderson.doctorName = ["Dr. Lisa Anderson"]
        dr_anderson.experienceYears = [14]
        dr_anderson.currentPatients = [0]
        dr_anderson.maxPatients = [7]
        dr_anderson.isAvailable = [True]
        dr_anderson.isOnDuty = [True]
        dr_anderson.currentShiftType = ["Day"]
        dr_anderson.worksIn = [neuro_dept]
        print("✓ Dr. Lisa Anderson (Senior Neurologist)")
        
        # Senior Surgeon
        dr_martinez = onto.Surgeon("DrMartinez")
        dr_martinez.doctorID = ["DOC007"]
        dr_martinez.doctorName = ["Dr. Carlos Martinez"]
        dr_martinez.experienceYears = [20]
        dr_martinez.currentPatients = [3]
        dr_martinez.maxPatients = [6]
        dr_martinez.isAvailable = [True]
        dr_martinez.isOnDuty = [True]
        dr_martinez.currentShiftType = ["Day"]
        dr_martinez.worksIn = [surgery_dept]
        print("✓ Dr. Carlos Martinez (Senior Surgeon)")
        
        # Senior Surgeon #2
        dr_garcia = onto.Surgeon("DrGarcia")
        dr_garcia.doctorID = ["DOC008"]
        dr_garcia.doctorName = ["Dr. Maria Garcia"]
        dr_garcia.experienceYears = [11]
        dr_garcia.currentPatients = [4]
        dr_garcia.maxPatients = [7]
        dr_garcia.isAvailable = [True]
        dr_garcia.isOnDuty = [True]
        dr_garcia.currentShiftType = ["Day"]
        dr_garcia.worksIn = [surgery_dept]
        print("✓ Dr. Maria Garcia (Senior Surgeon)")
        
        # Junior Surgeon
        dr_lee = onto.Surgeon("DrLee")
        dr_lee.doctorID = ["DOC009"]
        dr_lee.doctorName = ["Dr. David Lee"]
        dr_lee.experienceYears = [7]
        dr_lee.currentPatients = [3]
        dr_lee.maxPatients = [6]
        dr_lee.isAvailable = [True]
        dr_lee.isOnDuty = [True]
        dr_lee.currentShiftType = ["Day"]
        dr_lee.worksIn = [surgery_dept]
        print("✓ Dr. David Lee (Junior Surgeon)")
        
        # General Practitioners
        dr_white = onto.GeneralPractitioner("DrWhite")
        dr_white.doctorID = ["DOC010"]
        dr_white.doctorName = ["Dr. Jennifer White"]
        dr_white.experienceYears = [9]
        dr_white.currentPatients = [6]
        dr_white.maxPatients = [10]
        dr_white.isAvailable = [True]
        dr_white.isOnDuty = [True]
        dr_white.currentShiftType = ["Day"]
        dr_white.worksIn = [emergency_dept]
        print("✓ Dr. Jennifer White (Junior GP)")
        
        dr_harris = onto.GeneralPractitioner("DrHarris")
        dr_harris.doctorID = ["DOC011"]
        dr_harris.doctorName = ["Dr. Thomas Harris"]
        dr_harris.experienceYears = [13]
        dr_harris.currentPatients = [7]
        dr_harris.maxPatients = [10]
        dr_harris.isAvailable = [True]
        dr_harris.isOnDuty = [True]
        dr_harris.currentShiftType = ["Day"]
        dr_harris.worksIn = [emergency_dept]
        print("✓ Dr. Thomas Harris (Senior GP)")
        
        dr_clark = onto.GeneralPractitioner("DrClark")
        dr_clark.doctorID = ["DOC012"]
        dr_clark.doctorName = ["Dr. Amanda Clark"]
        dr_clark.experienceYears = [5]
        dr_clark.currentPatients = [2]
        dr_clark.maxPatients = [8]
        dr_clark.isAvailable = [True]
        dr_clark.isOnDuty = [True]
        dr_clark.currentShiftType = ["Day"]
        dr_clark.worksIn = [emergency_dept]
        print("✓ Dr. Amanda Clark (Junior GP)")
        
        # Off-duty doctor
        dr_night = onto.Cardiologist("DrNightShift")
        dr_night.doctorID = ["DOC013"]
        dr_night.doctorName = ["Dr. Night Cardiologist"]
        dr_night.experienceYears = [10]
        dr_night.currentPatients = [0]
        dr_night.maxPatients = [8]
        dr_night.isAvailable = [False]
        dr_night.isOnDuty = [False]
        dr_night.currentShiftType = ["Night"]
        dr_night.worksIn = [cardio_dept]
        print("✓ Dr. Night Cardiologist (Off Duty)")
        
        # Overworked doctor (at capacity)
        dr_busy = onto.Cardiologist("DrBusy")
        dr_busy.doctorID = ["DOC014"]
        dr_busy.doctorName = ["Dr. Busy Cardiologist"]
        dr_busy.experienceYears = [12]
        dr_busy.currentPatients = [8]
        dr_busy.maxPatients = [8]
        dr_busy.isAvailable = [False]
        dr_busy.isOnDuty = [True]
        dr_busy.currentShiftType = ["Day"]
        dr_busy.worksIn = [cardio_dept]
        print("✓ Dr. Busy Cardiologist (At Capacity)")
        
        print("\n" + "="*60)
        print("SAVING ONTOLOGY")
        print("="*60)
        
        # Save the ontology
        onto.save(file=ontology_path)
        print("✓ Ontology saved successfully!")
        
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"✓ 5 Departments created")
    print(f"✓ 7 Equipment items created")
    print(f"✓ 14 Doctors created:")
    print(f"  - 5 Cardiologists (3 senior, 2 junior/off-duty)")
    print(f"  - 3 Neurologists (2 senior, 1 junior)")
    print(f"  - 3 Surgeons (2 senior, 1 junior)")
    print(f"  - 3 General Practitioners (1 senior, 2 junior)")
    
    print("\n" + "="*60)
    print("NEXT STEPS")
    print("="*60)
    print("1. Run the web interface:")
    print("   python app.py")
    print("\n2. Open browser:")
    print("   http://localhost:5000")
    print("\n3. Load ontology path:")
    print(f"   {os.path.abspath(ontology_path)}")
    print("\n4. Try admitting patients!")
    print("="*60)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        ontology_path = sys.argv[1]
    else:
        ontology_path = "enhanced_hospital_ontology.owl"
    
    if not os.path.exists(ontology_path):
        print(f"❌ ERROR: Ontology file not found: {ontology_path}")
        print("\nUsage: python populate_simple_data.py <path_to_ontology.owl>")
        sys.exit(1)
    
    try:
        populate_simple_data(ontology_path)
        print("\n✅ SUCCESS! Sample data populated.")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
