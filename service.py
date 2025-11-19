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
        return None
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "email": email,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_one": events_one},
    }
    return res


async def post_events(db: Session, raw_data: schemas.PostEvents):
    organizer_id: int = raw_data.organizer_id
    title: str = raw_data.title
    description: str = raw_data.description
    start_time: str = convert_to_datetime(raw_data.start_time)
    location: str = raw_data.location
    is_published: int = raw_data.is_published
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "location": location,
        "created_at": created_at,
        "start_time": start_time,
        "description": description,
        "is_published": is_published,
        "organizer_id": organizer_id,
    }
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_inserted_record": events_inserted_record},
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    organizer_id: int = raw_data.organizer_id
    title: str = raw_data.title
    description: str = raw_data.description
    start_time: str = convert_to_datetime(raw_data.start_time)
    location: str = raw_data.location
    is_published: int = raw_data.is_published
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "location": location,
            "created_at": created_at,
            "start_time": start_time,
            "description": description,
            "is_published": is_published,
            "organizer_id": organizer_id,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_edited_record": events_edited_record},
    }
    return res


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_deleted": events_deleted},
    }
    return res


async def get_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    tickets_one = query.first()

    tickets_one = (
        (
            tickets_one.to_dict()
            if hasattr(tickets_one, "to_dict")
            else vars(tickets_one)
        )
        if tickets_one
        else tickets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_one": tickets_one},
    }
    return res


async def post_tickets(db: Session, raw_data: schemas.PostTickets):
    event_id: int = raw_data.event_id
    user_id: int = raw_data.user_id
    ticket_type: str = raw_data.ticket_type
    price: float = raw_data.price
    quantity: int = raw_data.quantity
    purchase_date: str = convert_to_datetime(raw_data.purchase_date)

    record_to_be_added = {
        "price": price,
        "user_id": user_id,
        "event_id": event_id,
        "quantity": quantity,
        "ticket_type": ticket_type,
        "purchase_date": purchase_date,
    }
    new_tickets = models.Tickets(**record_to_be_added)
    db.add(new_tickets)
    db.commit()
    db.refresh(new_tickets)
    tickets_inserted_record = new_tickets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_inserted_record": tickets_inserted_record},
    }
    return res


async def put_tickets_id(db: Session, raw_data: schemas.PutTicketsId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    user_id: int = raw_data.user_id
    ticket_type: str = raw_data.ticket_type
    price: float = raw_data.price
    quantity: int = raw_data.quantity
    purchase_date: str = convert_to_datetime(raw_data.purchase_date)

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))
    tickets_edited_record = query.first()

    if tickets_edited_record:
        for key, value in {
            "id": id,
            "price": price,
            "user_id": user_id,
            "event_id": event_id,
            "quantity": quantity,
            "ticket_type": ticket_type,
            "purchase_date": purchase_date,
        }.items():
            setattr(tickets_edited_record, key, value)

        db.commit()
        db.refresh(tickets_edited_record)

        tickets_edited_record = (
            tickets_edited_record.to_dict()
            if hasattr(tickets_edited_record, "to_dict")
            else vars(tickets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_edited_record": tickets_edited_record},
    }
    return res


async def delete_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tickets_deleted = record_to_delete.to_dict()
    else:
        tickets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_deleted": tickets_deleted},
    }
    return res


async def get_tickets(db: Session):

    query = db.query(models.Tickets)

    tickets_all = query.all()
    tickets_all = (
        [new_data.to_dict() for new_data in tickets_all] if tickets_all else tickets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_all": tickets_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_all": events_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
