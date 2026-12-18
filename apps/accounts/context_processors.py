def auth_flags(request):
    user = request.user

    context = {
        "is_logged_in": False,
        "is_admin": False,
        "is_agent": False,
        "is_customer": False,
    }

    if user.is_authenticated:
        context.update(
            {
                "is_logged_in": True,
                "is_admin": user.role == "admin",
                "is_agent": user.role == "agent",
                "is_customer": user.role == "customer",
            }
        )

    return context
