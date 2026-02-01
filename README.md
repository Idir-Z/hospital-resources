# Hospital Resource Management System
## Knowledge Representation and Ontologies Project

A complete hospital resource management system built with OWL ontologies and SWRL rules, featuring an intuitive web interface for patient admission, doctor assignment, and resource monitoring.

---

## 📋 Table of Contents
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Ontology Structure](#ontology-structure)
- [Web Interface](#web-interface)
- [API Endpoints](#api-endpoints)
- [Sample Data](#sample-data)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### Core Functionality
- **Intelligent Patient Admission**: Automatic doctor assignment based on ontology rules
- **Multi-level Emergency Classification**: 5-level severity system (Critical to Minor)
- **Resource Tracking**: Real-time monitoring of doctors, equipment, rooms, and departments
- **Alert System**: Automatic detection of resource overloads
- **Comprehensive Reports**: Generate insights on admissions, workload, and utilization

### Ontology Features
- **22 SWRL Rules**: Automated reasoning and inference
- **60+ Classes**: Complete hospital domain modeling
- **Priority Assignment**: Senior doctors for critical cases
- **Department Preferences**: Favor same-department assignments
- **Equipment Validation**: Ensure required equipment availability
- **Workload Balancing**: Prevent doctor overwork

---

## 🏗️ System Architecture

```
hospital_ontology_project/
├── enhanced_hospital_ontology.owl    # OWL ontology with SWRL rules
├── app.py                            # Flask web application
├── templates/                        # HTML templates
│   ├── base.html
│   ├── dashboard.html
│   ├── admit_patient.html
│   ├── admission_success.html
│   ├── search_doctors.html
│   ├── hospital_status.html
│   ├── reports.html
│   ├── alerts.html
│   └── setup.html
├── DOCUMENTATION.md                  # Technical documentation
├── README.md                         # This file
└── sample_data.py                    # Script to populate sample data
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Dependencies

```bash
pip install flask owlready2
```

### Step 2: Clone/Download Project Files

Download all project files to a directory:
```bash
cd hospital_ontology_project
```

### Step 3: Verify File Structure

Ensure you have:
- `enhanced_hospital_ontology.owl` - The ontology file
- `app.py` - The web application
- `templates/` directory with all HTML files

---

## 📖 Usage

### Starting the Application

1. **Navigate to project directory:**
```bash
cd /home/claude/hospital_ontology_project
```

2. **Run the Flask application:**
```bash
python app.py
```

3. **Open web browser:**
```
http://localhost:5000
```

4. **Load ontology on first run:**
- Enter path to `enhanced_hospital_ontology.owl`
- Click "Load Ontology"

### Using the System

#### 1. Dashboard
- View overall hospital statistics
- Monitor active alerts
- Quick access to all features

#### 2. Admit Patient
- Fill patient information form
- Select emergency type and severity
- System automatically assigns eligible doctor
- View assignment results

#### 3. Search Doctors
- Filter by specialization
- Filter by department
- Filter by availability status
- Filter by seniority

#### 4. Hospital Status
- View all departments
- Monitor doctor availability
- Track equipment usage
- Check room occupancy

#### 5. Generate Reports
- **Summary Report**: Overall statistics
- **Admissions Report**: All admitted patients
- **Doctor Workload**: Current patient loads
- **Department Utilization**: Capacity usage
- **Equipment Usage**: Equipment availability

#### 6. View Alerts
- Active system alerts
- Alert severity and type
- Recommended actions

---

## 🔬 Ontology Structure

### Emergency Classification

| Level | Classification | Description |
|-------|---------------|-------------|
| 5 | Critical | Life-threatening, needs immediate senior doctor |
| 4 | High | Urgent, requires prompt specialized care |
| 3 | Moderate | Serious but stable |
| 2 | Low | Non-urgent medical attention |
| 1 | Minor | Minor condition, low priority |

### Specializations and Emergencies

| Specialization | Handles | Required Equipment |
|---------------|---------|-------------------|
| Cardiologist | Cardiac Emergency | ECG, Defibrillator |
| Neurologist | Neurological Emergency | MRI |
| Surgeon | Surgical Emergency | Ventilator, Operating Room |
| General Practitioner | General Emergency | Basic equipment |

### Doctor Assignment Logic

```
Priority 1: Senior doctors (10+ years) for Critical/High emergencies (Level 4-5)
Priority 2: Doctors from patient's department
Priority 3: Any eligible doctor

Eligibility Requirements:
✓ Available (on duty)
✓ Compatible specialization
✓ Required equipment accessible
✓ Not overworked (below capacity)
```

---

## 💻 Web Interface

### Dashboard
- Real-time statistics cards
- Active alerts panel
- Quick action buttons

### Patient Admission Form
**Required Fields:**
- Patient ID
- Patient Name
- Age
- Emergency Type (Cardiac/Neurological/Surgical/General)
- Emergency Level (1-5)

**Optional:**
- Preferred Department

**Outcome:**
- Doctor automatically assigned via SWRL rules
- Success page shows assignment details
- Alerts if no eligible doctor found

### Search Doctors
**Filters:**
- Specialization
- Department
- Only Available
- Only Senior (10+ years)

**Results Show:**
- Doctor name and specialization
- Department and experience
- Current patient load
- Availability status

### Status Monitoring
**Tracks:**
- Department load and capacity
- Doctor availability and workload
- Equipment operational status
- Room occupancy

### Reports
**Available Reports:**
1. Summary - Overall statistics
2. Admissions - All patients
3. Doctor Workload - Utilization rates
4. Department Utilization - Capacity usage
5. Equipment Usage - Availability stats

### Alerts
**Alert Types:**
- Doctor Overload (capacity reached)
- Department Overload (capacity reached)
- Equipment Shortage (none available)
- Room Shortage (no beds available)

---

## 🔌 API Endpoints

### GET Endpoints

| Endpoint | Description |
|----------|-------------|
| `/` | Dashboard |
| `/admit-patient` | Patient admission form |
| `/search-doctors` | Doctor search interface |
| `/status` | Hospital status page |
| `/reports?type={type}` | Generate reports |
| `/alerts` | View all alerts |
| `/api/doctor/{id}` | Get doctor details (JSON) |
| `/api/department/{name}` | Get department details (JSON) |

### POST Endpoints

| Endpoint | Description |
|----------|-------------|
| `/setup` | Load ontology file |
| `/admit-patient` | Submit patient admission |
| `/search-doctors` | Search with filters |

---

## 📊 Sample Data

### Populating the Ontology

You can create sample data using Protégé or programmatically with Owlready2.

**Example: Creating a Doctor**

```python
from owlready2 import *

# Load ontology
onto = get_ontology("file://enhanced_hospital_ontology.owl").load()

# Create department
cardiology_dept = onto.CardiologyDepartment("CardiologyDept")
cardiology_dept.departmentName = ["Cardiology"]
cardiology_dept.currentPatientLoad = [10]
cardiology_dept.maxCapacity = [30]
cardiology_dept.availableBeds = [20]

# Create equipment
ecg = onto.ECG("ECG_001")
ecg.equipmentName = ["ECG Machine 1"]
ecg.numberAvailable = [3]
ecg.totalNumber = [5]
ecg.isOperational = [True]

# Link equipment to department
cardiology_dept.hasEquipment.append(ecg)

# Create doctor
dr_smith = onto.Cardiologist("Dr_Smith")
dr_smith.doctorName = ["Dr. John Smith"]
dr_smith.experienceYears = [15]
dr_smith.currentPatients = [3]
dr_smith.maxPatients = [8]
dr_smith.isAvailable = [True]
dr_smith.isOnDuty = [True]
dr_smith.currentShiftType = ["Day"]
dr_smith.worksIn = [cardiology_dept]

# Save
onto.save()
```

### Sample Individuals to Create

**Departments:**
- Emergency Department
- Cardiology Department
- Neurology Department
- Surgery Department
- ICU

**Doctors (5-10 per department):**
- 2-3 Cardiologists
- 2-3 Neurologists
- 2-3 Surgeons
- 2-3 General Practitioners

**Equipment:**
- 3-5 ECG machines
- 2-3 MRI machines
- 2-3 Defibrillators
- 3-5 Ventilators

**Rooms:**
- 10-15 ICU rooms
- 10-15 Private rooms
- 10-15 Shared rooms
- 3-5 Operating rooms

---

## 🔧 Troubleshooting

### Common Issues

**Issue: Ontology won't load**
- Check file path is absolute
- Ensure OWL file is valid
- Verify Owlready2 is installed

**Issue: No doctors assigned**
- Verify doctors exist with matching specialization
- Check doctors are marked as available and on duty
- Ensure required equipment exists
- Verify department has equipment

**Issue: Reasoner errors**
- Some SWRL rules may fail with incomplete data
- Ensure all required properties are set
- Check for circular references

**Issue: Templates not found**
- Verify templates/ directory exists
- Check all HTML files are present
- Ensure proper Flask directory structure

### Debug Mode

Enable Flask debug mode for detailed errors:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Testing the Reasoner

```python
from owlready2 import *

onto = get_ontology("file://enhanced_hospital_ontology.owl").load()

# Test reasoner
with onto:
    sync_reasoner_pellet()

# Check inferred classes
for doctor in onto.EligibleDoctor.instances():
    print(f"Eligible: {doctor.name}")
```

---

## 📚 Additional Resources

- **DOCUMENTATION.md** - Detailed technical documentation
- **Protégé** - For viewing/editing ontology visually
- **Owlready2 Docs** - Python ontology library documentation
- **OWL 2 Specification** - Web Ontology Language reference

---

## 👥 Project Team

**Course:** Knowledge Representation and Ontologies  
**Institution:** [Your University]  
**Year:** 2026

---

## 📝 License

This project is for educational purposes as part of a university course on Knowledge Representation.

---

## 🎯 Presentation Tips

### Demonstration Flow

1. **Introduction (2 min)**
   - Explain problem: Hospital resource management
   - Show ontology overview in Protégé

2. **Ontology Structure (5 min)**
   - Show classes and hierarchies
   - Explain SWRL rules
   - Demonstrate reasoning

3. **Live Demo (8 min)**
   - Open web interface
   - Admit a critical cardiac patient
   - Show automatic senior cardiologist assignment
   - Display alerts and reports

4. **Technical Deep Dive (5 min)**
   - Explain key rules (R17, R18, R19)
   - Show how eligibility is determined
   - Discuss priority system

5. **Q&A (5 min)**

### Key Points to Highlight

✅ Ontology-driven intelligent assignment  
✅ Multi-tier priority system  
✅ Real-time resource monitoring  
✅ Automatic alert generation  
✅ Comprehensive reporting  
✅ User-friendly interface  

---

## 🎬 Getting Started Checklist

- [ ] Install Python 3.8+
- [ ] Install dependencies (`pip install flask owlready2`)
- [ ] Download all project files
- [ ] Load ontology in web interface
- [ ] Create sample data (departments, doctors, equipment)
- [ ] Test patient admission
- [ ] Verify doctor assignment works
- [ ] Generate reports
- [ ] Check alerts system
- [ ] Prepare presentation

---

**Ready to revolutionize hospital resource management with ontologies! 🏥💡**