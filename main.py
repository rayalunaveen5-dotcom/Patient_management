from fastapi import FastAPI

app = FastAPI()

# Temporary Hospital Database
patients = {
    1: {
        "name": "Rahul",
        "age": 25,
        "gender": "Male",
        "disease": "Fever",
        "doctor": "Dr. Kumar",
        "room": "101"
    },
    2: {
        "name": "Priya",
        "age": 30,
        "gender": "Female",
        "disease": "Diabetes",
        "doctor": "Dr. Sharma",
        "room": "102"
    },
    3: {
        "name": "Amit",
        "age": 40,
        "gender": "Male",
        "disease": "Blood Pressure",
        "doctor": "Dr. Reddy",
        "room": "103"
    }
}


# GET - View all patients
@app.get("/patients")
def get_patients():
    return patients


# GET - View one patient
@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):
    if patient_id in patients:
        return patients[patient_id]

    return {"message": "Patient not found"}


# POST - Add a new patient
@app.post("/patients/{patient_id}")
def add_patient(
    patient_id: int,
    name: str,
    age: int,
    gender: str,
    disease: str,
    doctor: str,
    room: str
):
    if patient_id in patients:
        return {"message": "Patient already exists"}

    patients[patient_id] = {
        "name": name,
        "age": age,
        "gender": gender,
        "disease": disease,
        "doctor": doctor,
        "room": room
    }

    return {"message": "Patient added successfully"}


# PUT - Update patient details
@app.put("/patients/{patient_id}")
def update_patient(
    patient_id: int,
    name: str,
    age: int,
    gender: str,
    disease: str,
    doctor: str,
    room: str
):
    if patient_id not in patients:
        return {"message": "Patient not found"}

    patients[patient_id] = {
        "name": name,
        "age": age,
        "gender": gender,
        "disease": disease,
        "doctor": doctor,
        "room": room
    }

    return {"message": "Patient updated successfully"}


# DELETE - Remove a patient
@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int):
    if patient_id not in patients:
        return {"message": "Patient not found"}

    del patients[patient_id]

    return {"message": "Patient deleted successfully"}
