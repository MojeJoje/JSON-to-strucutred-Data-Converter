import json


def flattener(record):
    flat_dic = {}
    for key, value in record.items():
        if isinstance(value, dict):
            for sub_key, sub_value in value.items():
                flat_dic[f"{key}__{sub_key}"] = sub_value

        elif isinstance(value, list):

            if all(
                isinstance(item, (str, int, float, bool))
                for item in value
            ):

                flat_dic[key] = "|".join(
                    str(item) for item in value
                )

            else:

                flat_dic[key] = json.dumps(value)  
        else:
            flat_dic[key] = value
    return flat_dic 
                