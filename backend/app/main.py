
from fastapi import FastAPI
from backend.app.services.incident_service import create_incident
from backend.app.models.incident import IncidentCreate



# Create the FastAPI application
app = FastAPI(
    title="Intelligent Meeting Assistant",
    description="Backend services for IMA",
    version="0.1.0"
)

# Root endpoint
@app.get("/")
def root():
    return {
        "application": "Intelligent Meeting Assistant",
        "status": "running",
        "version": "0.1.0"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# @app.post("/incidents")
# def create_new_incident(): # why we cannot call this functyion directly from the service file? is because
#     # Http request cannot call a python function directly 
#     result = create_incident(
#         title="Database outage",
#         description="Production database is unavailable"
#     )

#     return result


@app.post("/incidents")
def create_new_incident(incident: IncidentCreate):

    result = create_incident(
        title=incident.title,
        description=incident.description,
        severity=incident.severity.value

    )

    return result
