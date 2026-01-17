from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_payroll_transactions_id(db: Session, id: int):

    query = db.query(models.PayrollTransactions)
    query = query.filter(and_(models.PayrollTransactions.id == id))

    payroll_transactions_one = query.first()

    payroll_transactions_one = (
        (
            payroll_transactions_one.to_dict()
            if hasattr(payroll_transactions_one, "to_dict")
            else vars(payroll_transactions_one)
        )
        if payroll_transactions_one
        else payroll_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_transactions_one": payroll_transactions_one},
    }
    return res


async def post_payroll_transactions(
    db: Session, raw_data: schemas.PostPayrollTransactions
):
    employee_id: int = raw_data.employee_id
    cycle_name: str = raw_data.cycle_name
    net_pay: float = raw_data.net_pay
    payment_status: str = raw_data.payment_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "net_pay": net_pay,
        "cycle_name": cycle_name,
        "employee_id": employee_id,
        "created_at_dt": created_at_dt,
        "payment_status": payment_status,
    }
    new_payroll_transactions = models.PayrollTransactions(**record_to_be_added)
    db.add(new_payroll_transactions)
    db.commit()
    # db.refresh(new_payroll_transactions)
    payroll_transactions_inserted_record = new_payroll_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "payroll_transactions_inserted_record": payroll_transactions_inserted_record
        },
    }
    return res


async def put_payroll_transactions_id(
    db: Session, raw_data: schemas.PutPayrollTransactionsId
):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    cycle_name: str = raw_data.cycle_name
    net_pay: float = raw_data.net_pay
    payment_status: str = raw_data.payment_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PayrollTransactions)
    query = query.filter(and_(models.PayrollTransactions.id == id))
    payroll_transactions_edited_record = query.first()

    if payroll_transactions_edited_record:
        for key, value in {
            "id": id,
            "net_pay": net_pay,
            "cycle_name": cycle_name,
            "employee_id": employee_id,
            "created_at_dt": created_at_dt,
            "payment_status": payment_status,
        }.items():
            setattr(payroll_transactions_edited_record, key, value)

        db.commit()

        # db.refresh(payroll_transactions_edited_record)

        payroll_transactions_edited_record = (
            payroll_transactions_edited_record.to_dict()
            if hasattr(payroll_transactions_edited_record, "to_dict")
            else vars(payroll_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "payroll_transactions_edited_record": payroll_transactions_edited_record
        },
    }
    return res


async def delete_payroll_transactions_id(db: Session, id: int):

    query = db.query(models.PayrollTransactions)
    query = query.filter(and_(models.PayrollTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payroll_transactions_deleted = record_to_delete.to_dict()
    else:
        payroll_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_transactions_deleted": payroll_transactions_deleted},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    role_id: int = raw_data.role_id
    manager_id: int = raw_data.manager_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "status": status,
        "role_id": role_id,
        "full_name": full_name,
        "manager_id": manager_id,
        "created_at_dt": created_at_dt,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    # db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def delete_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def post_attendance_records(db: Session, raw_data: schemas.PostAttendanceRecords):
    employee_id: int = raw_data.employee_id
    record_date_dt: str = convert_to_datetime(raw_data.record_date_dt)
    check_in_dt: str = convert_to_datetime(raw_data.check_in_dt)
    check_out_dt: str = convert_to_datetime(raw_data.check_out_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "check_in_dt": check_in_dt,
        "employee_id": employee_id,
        "check_out_dt": check_out_dt,
        "created_at_dt": created_at_dt,
        "record_date_dt": record_date_dt,
    }
    new_attendance_records = models.AttendanceRecords(**record_to_be_added)
    db.add(new_attendance_records)
    db.commit()
    # db.refresh(new_attendance_records)
    attendance_records_inserted_record = new_attendance_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "attendance_records_inserted_record": attendance_records_inserted_record
        },
    }
    return res


async def put_attendance_records_id(
    db: Session, raw_data: schemas.PutAttendanceRecordsId
):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    record_date_dt: str = convert_to_datetime(raw_data.record_date_dt)
    check_in_dt: str = convert_to_datetime(raw_data.check_in_dt)
    check_out_dt: str = convert_to_datetime(raw_data.check_out_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))
    attendance_records_edited_record = query.first()

    if attendance_records_edited_record:
        for key, value in {
            "id": id,
            "check_in_dt": check_in_dt,
            "employee_id": employee_id,
            "check_out_dt": check_out_dt,
            "created_at_dt": created_at_dt,
            "record_date_dt": record_date_dt,
        }.items():
            setattr(attendance_records_edited_record, key, value)

        db.commit()

        # db.refresh(attendance_records_edited_record)

        attendance_records_edited_record = (
            attendance_records_edited_record.to_dict()
            if hasattr(attendance_records_edited_record, "to_dict")
            else vars(attendance_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_edited_record": attendance_records_edited_record},
    }
    return res


async def delete_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_records_deleted = record_to_delete.to_dict()
    else:
        attendance_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_deleted": attendance_records_deleted},
    }
    return res


async def get_payroll_transactions(db: Session):

    query = db.query(models.PayrollTransactions)

    payroll_transactions_all = query.all()
    payroll_transactions_all = (
        [new_data.to_dict() for new_data in payroll_transactions_all]
        if payroll_transactions_all
        else payroll_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_transactions_all": payroll_transactions_all},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()

        # db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def get_attendance_records(db: Session):

    query = db.query(models.AttendanceRecords)

    attendance_records_all = query.all()
    attendance_records_all = (
        [new_data.to_dict() for new_data in attendance_records_all]
        if attendance_records_all
        else attendance_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_all": attendance_records_all},
    }
    return res


async def post_leave_requests(db: Session, raw_data: schemas.PostLeaveRequests):
    employee_id: int = raw_data.employee_id
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: str = convert_to_datetime(raw_data.end_date_dt)
    approval_status: str = raw_data.approval_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "employee_id": employee_id,
        "end_date_dt": end_date_dt,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
        "approval_status": approval_status,
    }
    new_leave_requests = models.LeaveRequests(**record_to_be_added)
    db.add(new_leave_requests)
    db.commit()
    # db.refresh(new_leave_requests)
    leave_requests_inserted_record = new_leave_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_inserted_record": leave_requests_inserted_record},
    }
    return res


async def put_leave_requests_id(db: Session, raw_data: schemas.PutLeaveRequestsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    end_date_dt: str = convert_to_datetime(raw_data.end_date_dt)
    approval_status: str = raw_data.approval_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.id == id))
    leave_requests_edited_record = query.first()

    if leave_requests_edited_record:
        for key, value in {
            "id": id,
            "employee_id": employee_id,
            "end_date_dt": end_date_dt,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
            "approval_status": approval_status,
        }.items():
            setattr(leave_requests_edited_record, key, value)

        db.commit()

        # db.refresh(leave_requests_edited_record)

        leave_requests_edited_record = (
            leave_requests_edited_record.to_dict()
            if hasattr(leave_requests_edited_record, "to_dict")
            else vars(leave_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_edited_record": leave_requests_edited_record},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def get_leave_requests(db: Session):

    query = db.query(models.LeaveRequests)

    leave_requests_all = query.all()
    leave_requests_all = (
        [new_data.to_dict() for new_data in leave_requests_all]
        if leave_requests_all
        else leave_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_all": leave_requests_all},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def get_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    attendance_records_one = query.first()

    attendance_records_one = (
        (
            attendance_records_one.to_dict()
            if hasattr(attendance_records_one, "to_dict")
            else vars(attendance_records_one)
        )
        if attendance_records_one
        else attendance_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_one": attendance_records_one},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {"role_name": role_name, "created_at_dt": created_at_dt}
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    # db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def get_leave_requests_id(db: Session, id: int):

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.id == id))

    leave_requests_one = query.first()

    leave_requests_one = (
        (
            leave_requests_one.to_dict()
            if hasattr(leave_requests_one, "to_dict")
            else vars(leave_requests_one)
        )
        if leave_requests_one
        else leave_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_one": leave_requests_one},
    }
    return res


async def get_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def delete_leave_requests_id(db: Session, id: int):

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leave_requests_deleted = record_to_delete.to_dict()
    else:
        leave_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_deleted": leave_requests_deleted},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def put_employees_id(db: Session, raw_data: schemas.PutEmployeesId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    manager_id: int = raw_data.manager_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "role_id": role_id,
            "full_name": full_name,
            "manager_id": manager_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()

        # db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res
