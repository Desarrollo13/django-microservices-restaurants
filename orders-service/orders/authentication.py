import jwt

from django.conf import settings


def get_user_from_token(request):

    auth_header = request.headers.get('Authorization')

    if not auth_header:
        return None

    try:

        token = auth_header.split(' ')[1]

        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=['HS256']
        )

        return payload

    except Exception:
        return None