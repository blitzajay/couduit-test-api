from jsonschema import validate, ValidationError


def validate_schema(instance, schema):
    try:
        validate(instance=instance, schema=schema)
        is_valid = True
        error_message = None
    except ValidationError as e:
        is_valid = False
        error_message = e.message

    if is_valid == True:
        return is_valid, error_message
    else:
        return is_valid, error_message