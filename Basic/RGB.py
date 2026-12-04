class RGB:
    def __init__(self, r=255, g=255, b=255):
        self.__R = r
        self.__G = g
        self.__B = b

    def __str__(self):
        return f"#{self.__R:02x}{self.__G:02x}{self.__B:02x}"