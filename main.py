import pymysql
from typing import Literal
from fastapi import FastAPI, HTTPException
from database import get_connection
from pydantic import BaseModel #validate and structure the data
app = FastAPI()

class JobApplication(BaseModel):
    company: str
    role: str
    status: Literal["Applied", "Interview", "Selected", "Rejected"] = "Applied"

class StatusUpdate(BaseModel):
    status: Literal["Applied", "Interview", "Selected", "Rejected"]

@app.get("/") # we will get this message at home page of server
def home():
    return {"message": "Jobtrack is running"}

@app.post("/applications")
def create_application(job: JobApplication):
    connection = None

    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO applications (company, role, status) VALUES (%s, %s, %s)",
                (job.company, job.role, job.status)
            )
            new_id = cursor.lastrowid

        connection.commit()
        return {
            "id": new_id,
            "company": job.company,
            "role": job.role,
            "status": job.status
        }
    except pymysql.MySQLError:
        if connection is not None:
            connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )
    finally:
        if connection is not None:
            connection.close()

@app.get("/applications")
def get_applications():
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM applications")
            rows = cursor.fetchall()
        return rows
    except pymysql.MySQLError:
        raise HTTPException(
          status_code=500,
          detail="Database operation failed"
        )
    finally:
        if connection is not None:
            connection.close()


@app.get("/applications/{application_id}")
def get_application(application_id: int):
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM applications WHERE id = %s",
                (application_id,)
            )
            application = cursor.fetchone()
            if application is None:
                raise HTTPException(
                status_code=404,
                detail="Application not found"
                )

        return application
    except pymysql.MySQLError:
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

    finally:
        if connection is not None:
            connection.close()

@app.patch("/applications/{application_id}")
def update_application(application_id: int, update: StatusUpdate):
    connection = None

    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM applications WHERE id = %s",
                (application_id,)
            )
            if cursor.fetchone() is None:
                raise HTTPException(
                status_code=404,
                detail="Application not found"
                )
            cursor.execute(
                "UPDATE applications SET status = %s WHERE id = %s",
                (update.status, application_id)
            )
        connection.commit()
        return {
            "application_id": application_id,
            "new_status": update.status
        }
    except pymysql.MySQLError:
        if connection is not None:
            connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

    finally:
        if connection is not None:
            connection.close()


@app.delete("/applications/{application_id}")
def delete_application(application_id: int):
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM applications WHERE id = %s",
                (application_id,)
            )

            deleted_rows = cursor.rowcount

        if deleted_rows == 0:
            raise HTTPException(
                status_code=404,
                detail="Application not found"
            )

        connection.commit()

        return {"message": "Application deleted successfully"}

    except pymysql.MySQLError:
        if connection is not None:
            connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

    finally:
        if connection is not None:
            connection.close()