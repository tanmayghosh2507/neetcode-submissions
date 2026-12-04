class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        
        hand.sort()
        freq_map = defaultdict(int)
        for card in hand:
            freq_map[card] += 1
        
        for card in hand:
            if freq_map[card]:
                for i in range(card, card + groupSize):
                    if not freq_map[i]:
                        return False

                    freq_map[i] -= 1
        
        return True
