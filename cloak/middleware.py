from django.contrib.auth import get_user_model
from . import SESSION_USER_KEY, can_cloak_as

class CloakMiddleware:
    """
    This middleware class checks to see if a cloak session variable is
    set, and overrides the request.user object with the cloaked user
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user.is_cloaked = False
        if SESSION_USER_KEY in request.session:
            User = get_user_model()
            try:
                user = User._default_manager.get(pk=request.session[SESSION_USER_KEY])
            except User.DoesNotExist:
                pass
            else:
                if can_cloak_as(request.user, user):
                    request.user = user
                    request.user.is_cloaked = True

        response = self.get_response(request)
        return response
