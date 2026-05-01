from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Circles(BaseModel):
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCircles(BaseModel):
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CircleMembers(BaseModel):
    user_id: int
    circle_id: int


class ReadCircleMembers(BaseModel):
    user_id: int
    circle_id: int
    class Config:
        from_attributes = True


class Photos(BaseModel):
    circle_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPhotos(BaseModel):
    circle_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reactions(BaseModel):
    photo_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    emoji: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReactions(BaseModel):
    photo_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    emoji: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCircleMembers(BaseModel):
    user_id: Union[int, float] = Field(...)
    circle_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutCircleMembersUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    circle_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostPhotos(BaseModel):
    circle_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPhotosId(BaseModel):
    id: Union[int, float] = Field(...)
    circle_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    image_url: Optional[str]=None
    caption: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReactions(BaseModel):
    photo_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    emoji: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCircles(BaseModel):
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCirclesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    photo_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    emoji: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    username: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCircleMembersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_circle_members_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteCircleMembersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_circle_members_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetPhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_reactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCirclesIdQueryParams(BaseModel):
    """Query parameter validation for get_circles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCirclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_circles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
