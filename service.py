from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_circle_members(request: Request, db: Session):

    query = db.query(models.CircleMembers)

    circle_members_all = query.all()
    circle_members_all = (
        [new_data.to_dict() for new_data in circle_members_all]
        if circle_members_all
        else circle_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circle_members_all": circle_members_all},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "username": username,
        "created_at_dt": created_at_dt,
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


async def get_circle_members_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.CircleMembers)
    query = query.filter(and_(models.CircleMembers.user_id == user_id))

    circle_members_one = query.first()

    circle_members_one = (
        (
            circle_members_one.to_dict()
            if hasattr(circle_members_one, "to_dict")
            else vars(circle_members_one)
        )
        if circle_members_one
        else circle_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circle_members_one": circle_members_one},
    }
    return res


async def post_circle_members(
    request: Request,
    db: Session,
    raw_data: schemas.PostCircleMembers,
):
    user_id: Union[int, float] = raw_data.user_id
    circle_id: Union[int, float] = raw_data.circle_id

    record_to_be_added = {"user_id": user_id, "circle_id": circle_id}
    new_circle_members = models.CircleMembers(**record_to_be_added)
    db.add(new_circle_members)
    db.commit()
    db.refresh(new_circle_members)
    circle_members_inserted_record = new_circle_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circle_members_inserted_record": circle_members_inserted_record},
    }
    return res


async def put_circle_members_user_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCircleMembersUserId,
):
    user_id: Union[int, float] = raw_data.user_id
    circle_id: Union[int, float] = raw_data.circle_id

    query = db.query(models.CircleMembers)
    query = query.filter(and_(models.CircleMembers.user_id == user_id))
    circle_members_edited_record = query.first()

    if circle_members_edited_record:
        for key, value in {"user_id": user_id, "circle_id": circle_id}.items():
            setattr(circle_members_edited_record, key, value)

        db.commit()

        db.refresh(circle_members_edited_record)

        circle_members_edited_record = (
            circle_members_edited_record.to_dict()
            if hasattr(circle_members_edited_record, "to_dict")
            else vars(circle_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circle_members_edited_record": circle_members_edited_record},
    }
    return res


async def delete_circle_members_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.CircleMembers)
    query = query.filter(and_(models.CircleMembers.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        circle_members_deleted = record_to_delete.to_dict()
    else:
        circle_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circle_members_deleted": circle_members_deleted},
    }
    return res


async def get_photos(request: Request, db: Session):

    query = db.query(models.Photos)

    photos_all = query.all()
    photos_all = (
        [new_data.to_dict() for new_data in photos_all] if photos_all else photos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_all": photos_all},
    }
    return res


async def get_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    photos_one = query.first()

    photos_one = (
        (photos_one.to_dict() if hasattr(photos_one, "to_dict") else vars(photos_one))
        if photos_one
        else photos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_one": photos_one},
    }
    return res


async def post_photos(
    request: Request,
    db: Session,
    raw_data: schemas.PostPhotos,
):
    circle_id: Union[int, float] = raw_data.circle_id
    user_id: Union[int, float] = raw_data.user_id
    image_url: str = raw_data.image_url
    caption: str = raw_data.caption
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "caption": caption,
        "user_id": user_id,
        "circle_id": circle_id,
        "image_url": image_url,
        "created_at_dt": created_at_dt,
    }
    new_photos = models.Photos(**record_to_be_added)
    db.add(new_photos)
    db.commit()
    db.refresh(new_photos)
    photos_inserted_record = new_photos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_inserted_record": photos_inserted_record},
    }
    return res


async def put_photos_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPhotosId,
):
    id: Union[int, float] = raw_data.id
    circle_id: Union[int, float] = raw_data.circle_id
    user_id: Union[int, float] = raw_data.user_id
    image_url: str = raw_data.image_url
    caption: str = raw_data.caption
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))
    photos_edited_record = query.first()

    if photos_edited_record:
        for key, value in {
            "id": id,
            "caption": caption,
            "user_id": user_id,
            "circle_id": circle_id,
            "image_url": image_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(photos_edited_record, key, value)

        db.commit()

        db.refresh(photos_edited_record)

        photos_edited_record = (
            photos_edited_record.to_dict()
            if hasattr(photos_edited_record, "to_dict")
            else vars(photos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_edited_record": photos_edited_record},
    }
    return res


async def get_reactions(request: Request, db: Session):

    query = db.query(models.Reactions)

    reactions_all = query.all()
    reactions_all = (
        [new_data.to_dict() for new_data in reactions_all]
        if reactions_all
        else reactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reactions_all": reactions_all},
    }
    return res


async def get_reactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reactions)
    query = query.filter(and_(models.Reactions.id == id))

    reactions_one = query.first()

    reactions_one = (
        (
            reactions_one.to_dict()
            if hasattr(reactions_one, "to_dict")
            else vars(reactions_one)
        )
        if reactions_one
        else reactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reactions_one": reactions_one},
    }
    return res


async def post_reactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostReactions,
):
    photo_id: Union[int, float] = raw_data.photo_id
    user_id: Union[int, float] = raw_data.user_id
    emoji: str = raw_data.emoji
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "emoji": emoji,
        "user_id": user_id,
        "photo_id": photo_id,
        "created_at_dt": created_at_dt,
    }
    new_reactions = models.Reactions(**record_to_be_added)
    db.add(new_reactions)
    db.commit()
    db.refresh(new_reactions)
    reactions_inserted_record = new_reactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reactions_inserted_record": reactions_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "username": username,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """-tXUsU3w278aFRxCiwy2iYYIHEL_ZINSQh6qCCfjCRo=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_circles(request: Request, db: Session):

    query = db.query(models.Circles)

    circles_all = query.all()
    circles_all = (
        [new_data.to_dict() for new_data in circles_all] if circles_all else circles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circles_all": circles_all},
    }
    return res


async def get_circles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Circles)
    query = query.filter(and_(models.Circles.id == id))

    circles_one = query.first()

    circles_one = (
        (
            circles_one.to_dict()
            if hasattr(circles_one, "to_dict")
            else vars(circles_one)
        )
        if circles_one
        else circles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circles_one": circles_one},
    }
    return res


async def post_circles(
    request: Request,
    db: Session,
    raw_data: schemas.PostCircles,
):
    name: str = raw_data.name
    invite_code: str = raw_data.invite_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "invite_code": invite_code,
        "created_at_dt": created_at_dt,
    }
    new_circles = models.Circles(**record_to_be_added)
    db.add(new_circles)
    db.commit()
    db.refresh(new_circles)
    circles_inserted_record = new_circles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circles_inserted_record": circles_inserted_record},
    }
    return res


async def put_circles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCirclesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    invite_code: str = raw_data.invite_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Circles)
    query = query.filter(and_(models.Circles.id == id))
    circles_edited_record = query.first()

    if circles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "invite_code": invite_code,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(circles_edited_record, key, value)

        db.commit()

        db.refresh(circles_edited_record)

        circles_edited_record = (
            circles_edited_record.to_dict()
            if hasattr(circles_edited_record, "to_dict")
            else vars(circles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circles_edited_record": circles_edited_record},
    }
    return res


async def put_reactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReactionsId,
):
    id: Union[int, float] = raw_data.id
    photo_id: Union[int, float] = raw_data.photo_id
    user_id: Union[int, float] = raw_data.user_id
    emoji: str = raw_data.emoji
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reactions)
    query = query.filter(and_(models.Reactions.id == id))
    reactions_edited_record = query.first()

    if reactions_edited_record:
        for key, value in {
            "id": id,
            "emoji": emoji,
            "user_id": user_id,
            "photo_id": photo_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(reactions_edited_record, key, value)

        db.commit()

        db.refresh(reactions_edited_record)

        reactions_edited_record = (
            reactions_edited_record.to_dict()
            if hasattr(reactions_edited_record, "to_dict")
            else vars(reactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reactions_edited_record": reactions_edited_record},
    }
    return res


async def delete_reactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reactions)
    query = query.filter(and_(models.Reactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reactions_deleted = record_to_delete.to_dict()
    else:
        reactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reactions_deleted": reactions_deleted},
    }
    return res


async def delete_photos_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        photos_deleted = record_to_delete.to_dict()
    else:
        photos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_deleted": photos_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJpdHNseWNoZWUwMDdAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiMWU2MGViN2Y4Y2E4NDZmOTgzNmEyMTA1MTM0MWRmZGIiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjExNCIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiMWU2MGViN2Y4Y2E4NDZmOTgzNmEyMTA1MTM0MWRmZGIiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzgyNDAxMTgsICJleHBpcnlfdGltZSI6IDE3NzgyNDAxMTh9_ctdprmlQiMhBk7GtdkdSZFA4F0bDETC4U6u0_QOVlJO0vbm6c78R_zvM1GeA8BIFkqYlFNQvhnfEaOKBKsPAw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_f93674585f18464689441561c619d2b5",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def delete_circles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Circles)
    query = query.filter(and_(models.Circles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        circles_deleted = record_to_delete.to_dict()
    else:
        circles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"circles_deleted": circles_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """-tXUsU3w278aFRxCiwy2iYYIHEL_ZINSQh6qCCfjCRo="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """-tXUsU3w278aFRxCiwy2iYYIHEL_ZINSQh6qCCfjCRo="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {
        "email": email,
        "password": encrypt_pass,
        "username": username,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
