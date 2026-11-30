from django.utils.crypto import salted_hmac
from rest_framework.throttling import SimpleRateThrottle


class LoginIPThrottle(SimpleRateThrottle):
    scope = "login_ip"
    rate = "30/min"

    def get_cache_key(self, request, view):
        return self.cache_format % {"scope": self.scope, "ident": request.META.get("REMOTE_ADDR", "unknown")}


class LoginAccountThrottle(SimpleRateThrottle):
    scope = "login_account"
    rate = "10/min"

    def get_cache_key(self, request, view):
        login = str(request.data.get("login", ""))[:150].lower().strip()
        return self.cache_format % {"scope": self.scope, "ident": salted_hmac("login", login).hexdigest()}
