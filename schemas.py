from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadEmployees(BaseModel):
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AttendanceRecords(BaseModel):
    employee_id: Optional[int]=None
    record_date_dt: Optional[Any]=None
    check_in_dt: Optional[Any]=None
    check_out_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadAttendanceRecords(BaseModel):
    employee_id: Optional[int]=None
    record_date_dt: Optional[Any]=None
    check_in_dt: Optional[Any]=None
    check_out_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaveRequests(BaseModel):
    employee_id: Optional[int]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    approval_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadLeaveRequests(BaseModel):
    employee_id: Optional[int]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    approval_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PayrollTransactions(BaseModel):
    employee_id: Optional[int]=None
    cycle_name: Optional[str]=None
    net_pay: Optional[float]=None
    payment_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayrollTransactions(BaseModel):
    employee_id: Optional[int]=None
    cycle_name: Optional[str]=None
    net_pay: Optional[float]=None
    payment_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPayrollTransactions(BaseModel):
    employee_id: Optional[int]=None
    cycle_name: Optional[str]=None
    net_pay: Optional[Any]=None
    payment_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPayrollTransactionsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    cycle_name: Optional[str]=None
    net_pay: Optional[Any]=None
    payment_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendanceRecords(BaseModel):
    employee_id: Optional[int]=None
    record_date_dt: Optional[str]=None
    check_in_dt: Optional[str]=None
    check_out_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    record_date_dt: Optional[str]=None
    check_in_dt: Optional[str]=None
    check_out_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: int = Field(...)
    role_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaveRequests(BaseModel):
    employee_id: Optional[int]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    approval_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaveRequestsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    approval_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: int = Field(...)
    role_id: Optional[int]=None
    manager_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPayrollTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_payroll_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePayrollTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payroll_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRolesIdQueryParams(BaseModel):
    """Query parameter validation for get_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaveRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaveRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRolesIdQueryParams(BaseModel):
    """Query parameter validation for delete_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
