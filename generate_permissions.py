from models.models import Permission

def add_model_level_permissions(models, session):
    permission = []
    actions = ["add", "read", "update", "delete"]
    for model in models:
        for action in actions:
            permission.append(
                {
                    "name":f"{action}_{model}",
                    "description":f"{action} {model}",
                }
            )
    session.execute(Permission.__table__.insert(), permission)
    session.commit()