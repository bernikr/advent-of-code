import portion


class IntInterval(portion.AbstractDiscreteInterval):
    _step = 1


portion_integer = portion.create_api(IntInterval)
