def deep_flatten(lst):
    result = []
    for element in lst:
        if isinstance(element, list):
            result.extend(deep_flatten(element))
        else:
            result.append(element)
    return result
