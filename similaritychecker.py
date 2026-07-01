class SimilarityChecker():
    def get_length_score(self, a: str, b: str):
        if len(a) < len(b):
            a, b = b, a

        if len(a) >= len(b) * 2:
            return 0

        return int((1.0 - (len(a) - len(b)) / len(b)) * 60)

    def get_alpha_score(self, a:str, b:str):
        return 0