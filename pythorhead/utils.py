from datetime import datetime


def json_serializer(obj: object):
    if isinstance(obj, datetime):
        return obj.isoformat()  # Convert datetime to ISO 8601 string
    else:
        return obj
