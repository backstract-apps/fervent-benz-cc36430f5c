from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[Any]=None
    location: Optional[str]=None
    is_published: Optional[int]=None
    created_at: Optional[Any]=None


class ReadEvents(BaseModel):
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[Any]=None
    location: Optional[str]=None
    is_published: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tickets(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    ticket_type: Optional[str]=None
    price: Optional[float]=None
    quantity: Optional[int]=None
    purchase_date: Optional[Any]=None


class ReadTickets(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    ticket_type: Optional[str]=None
    price: Optional[float]=None
    quantity: Optional[int]=None
    purchase_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[str]=None
    location: Optional[str]=None
    is_published: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: Optional[int]=None
    organizer_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[str]=None
    location: Optional[str]=None
    is_published: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTickets(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    ticket_type: Optional[str]=None
    price: Optional[Any]=None
    quantity: Optional[int]=None
    purchase_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutTicketsId(BaseModel):
    id: Optional[int]=None
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    ticket_type: Optional[str]=None
    price: Optional[Any]=None
    quantity: Optional[int]=None
    purchase_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

