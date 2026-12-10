from functools import wraps
from flask import abort
from flask_login import current_user

# Only allows allowed account types to access certain urls
def role_required(*allowed_roles):
    def decorator(view_function):
        @wraps(view_function)
        def wrapped_view(*args, **kwargs):

            # Check authentication
            if not current_user.is_authenticated:
                abort(401)

            # Check account status
            if not current_user.is_active:
                abort(403)

            # Get user's role
            if not current_user.role:
                abort(403)

            user_role = current_user.role.name

            # Check if role is permitted
            if user_role not in allowed_roles:
                abort(403)

            return view_function(*args, **kwargs)

        return wrapped_view
    return decorator
            

            