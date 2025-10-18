from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from database import  get_next_post_id,fake_posts_db,fake_users_db
from schemas import PostCreate, Post, User, Like, Comment
from dependencies import get_current_user

router = APIRouter(prefix="/posts", tags=["posts"])

@router.post("/", response_model=Post, status_code=status.HTTP_201_CREATED)
def create_post(payload: PostCreate, current_user: User = Depends(get_current_user)):
    new_id = get_next_post_id()
    post_obj = {
        "id": new_id,
        "text": payload.text,
        "owner_id": current_user.id,
        "likes": [],
        "comments": []
    }
    fake_posts_db.append(post_obj)
    return post_obj

@router.get("/", response_model=List[Post])
def get_posts():
    return fake_posts_db

@router.delete("/{post_id}")
def delete_post(post_id: int, current_user: User = Depends(get_current_user)):
    for idx, post in enumerate(fake_posts_db):
        if post["id"] == post_id:
            if post["owner_id"] != current_user.id:
                raise HTTPException(status_code=403, detail="Not allowed to delete this post")
            fake_posts_db.pop(idx)
            return {"detail": "Post deleted"}
    raise HTTPException(status_code=404, detail="Post not found")
