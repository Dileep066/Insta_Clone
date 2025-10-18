from typing import List, Dict, Any

# Fake database for posts
fake_posts_db: List[Dict[str, Any]] = [
    {
        "id": 1,
        "text": "Hello Instagram! This is my first post! 📸",
        "owner_id": 1,
        "likes": [{"user_id": 2, "username": "jane_doe"}],
        "comments": [
            {"user_id": 2, "username": "jane_doe", "text": "Great first post! 👏"}
        ]
    },
    {
        "id": 2,
        "text": "Beautiful sunset today! 🌅",
        "owner_id": 2,
        "likes": [{"user_id": 1, "username": "john_smith"}],
        "comments": []
    }
]

# Fake database for users
fake_users_db: List[Dict[str, Any]] = [
    {
        "id": 1,
        "username": "john_smith",
        "email": "john@example.com",
        "full_name": "John Smith"
    },
    {
        "id": 2,
        "username": "jane_doe",
        "email": "jane@example.com",
        "full_name": "Jane Doe"
    }
]

def get_next_post_id() -> int:
    """Get the next available post ID"""
    if not fake_posts_db:
        return 1
    return max(post["id"] for post in fake_posts_db) + 1

def get_user_by_id(user_id: int) -> Dict[str, Any]:
    """Get user by ID"""
    for user in fake_users_db:
        if user["id"] == user_id:
            return user
    return None

def get_user_by_username(username: str) -> Dict[str, Any]:
    """Get user by username"""
    for user in fake_users_db:
        if user["username"] == username:
            return user
    return None
