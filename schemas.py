from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    name: Optional[str]=None
    primary_contact_email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    primary_contact_email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    client_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    trade_show_name: Optional[str]=None
    start_date: Optional[datetime.date]=None
    deadline: Optional[datetime.date]=None
    budget_amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    client_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    trade_show_name: Optional[str]=None
    start_date: Optional[datetime.date]=None
    deadline: Optional[datetime.date]=None
    budget_amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.date]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[datetime.date]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Files(BaseModel):
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    size_bytes: Optional[int]=None
    version: Optional[int]=None
    is_latest_version: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadFiles(BaseModel):
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    size_bytes: Optional[int]=None
    version: Optional[int]=None
    is_latest_version: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Approvals(BaseModel):
    file_id: Optional[int]=None
    approver_user_id: Optional[int]=None
    status: Optional[str]=None
    comments: Optional[str]=None
    requested_at: Optional[Any]=None
    responded_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadApprovals(BaseModel):
    file_id: Optional[int]=None
    approver_user_id: Optional[int]=None
    status: Optional[str]=None
    comments: Optional[str]=None
    requested_at: Optional[Any]=None
    responded_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutFilesId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    size_bytes: Optional[int]=None
    version: Optional[int]=None
    is_latest_version: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Optional[int]=None
    client_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    trade_show_name: Optional[str]=None
    start_date: Optional[Any]=None
    deadline: Optional[Any]=None
    budget_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostApprovals(BaseModel):
    file_id: Optional[int]=None
    approver_user_id: Optional[int]=None
    status: Optional[str]=None
    comments: Optional[str]=None
    requested_at: Optional[str]=None
    responded_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    name: Optional[str]=None
    primary_contact_email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    primary_contact_email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    client_id: Optional[int]=None
    manager_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    trade_show_name: Optional[str]=None
    start_date: Optional[Any]=None
    deadline: Optional[Any]=None
    budget_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    project_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutApprovalsId(BaseModel):
    id: Optional[int]=None
    file_id: Optional[int]=None
    approver_user_id: Optional[int]=None
    status: Optional[str]=None
    comments: Optional[str]=None
    requested_at: Optional[str]=None
    responded_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFiles(BaseModel):
    project_id: Optional[int]=None
    task_id: Optional[int]=None
    uploaded_by_user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_type: Optional[str]=None
    size_bytes: Optional[int]=None
    version: Optional[int]=None
    is_latest_version: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    client_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

