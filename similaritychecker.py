class SimilarityChecker():
    def get_length_score(self, a: str, b: str):
        if len(a) < len(b):
            a, b = b, a

        if len(a) >= len(b) * 2:
            return 0

        return int((1.0 - (len(a) - len(b)) / len(b)) * 60)

    def get_alpha_score(self, a: str, b:str):
        alpha_a = set(a)
        alpha_b = set(b)
        alpah_tot = alpha_a | alpha_b
        alpah_intersection = alpha_a & alpha_b
        return int(len(alpah_intersection) / len(alpah_tot) * 40)