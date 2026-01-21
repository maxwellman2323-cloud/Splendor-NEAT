# -*- coding: utf-8 -*-
"""
Created on Wed Jan  7 23:26:01 2026

@author: total
"""
import random

class Card:
    def __init__(self, brown_cost, white_cost, blue_cost, red_cost, green_cost, card_color, victory_points):
        self.brown_cost = brown_cost
        self.white_cost = white_cost
        self.blue_cost = blue_cost
        self.red_cost = red_cost
        self.green_cost = green_cost
        self.card_color = card_color
        self.victory_points = victory_points
        
class Player:
    def __init__(self):
        self.reserve = []
        self.VP = 0
        self.gems = [0, 0, 0, 0, 0, 0,]
        self.bonuses = [[], [], [], [], []]


class CardSlot:
    def __init__(self, card, tier):
        self.card = card
        self.tier = tier
        
startPile = 4
brPile = startPile
wPile = startPile
blPile = startPile
rPile = startPile
gPile = startPile
resPile = 5


class Sim:
    def __init__(self, seed = None):
        self.rng = random.Random(seed)
        self.deck4 = [
            Card(0, 0, 0, 4, 4, "NA", 3),
            Card(0, 3, 3, 0, 3, "NA", 3),
            Card(3, 0, 0, 3, 3, "NA", 3),
            Card(0, 0, 3, 3, 3, "NA", 3),
            Card(4, 4, 0, 0, 0, "NA", 3),
            Card(3, 3, 0, 3, 0, "NA", 3),
            Card(0, 0, 4, 0, 4, "NA", 3),
            Card(3, 3, 3, 0, 0, "NA", 3),
            Card(4, 0, 0, 4, 0, "NA", 3),
            Card(0, 4, 4, 0, 0, "NA", 3)
        ]
        self.rng.shuffle(self.deck4)
        self.player = [Player(), Player(), Player(), Player()]
        self.t = 0
        self.done = False
        self.decks = self._init_decks()
        self.nobles = [CardSlot(self.deck4[0], 4), CardSlot(self.deck4[1], 4),
                       CardSlot(self.deck4[2], 4), CardSlot(self.deck4[3], 4),
                       CardSlot(self.deck4[4], 4)]
        self.gemPiles = [4, 4, 4, 4, 4, 5]
        
        self.cardSlotList = self._init_cardSlotList()
        
        self.drawCard(0, 0)
        self.drawCard(0, 1)
        self.drawCard(0, 2)
        self.drawCard(0, 3)
        
        self.drawCard(1, 0)
        self.drawCard(1, 1)
        self.drawCard(1, 2)
        self.drawCard(1, 3)
        
        self.drawCard(2, 0)
        self.drawCard(2, 1)
        self.drawCard(2, 2)
        self.drawCard(2, 3)
        
        self.skips = 0
    def _init_decks(self):
        decks = {
        0: [
            Card(2, 0, 2, 0, 0, "white", 0),
            Card(1, 0, 1, 1, 1, "white", 0),
            Card(1, 1, 1, 0, 1, "red", 0),
            Card(0, 0, 0, 0, 3, "brown", 0),
            Card(1, 1, 1, 1, 0, "green", 0),
            Card(3, 1, 0, 1, 0, "red", 0),
            Card(0, 0, 0, 4, 0, "blue", 1),
            Card(0, 1, 0, 2, 2, "blue", 0),
            Card(2, 1, 1, 1, 0, "green", 0),
            Card(0, 2, 2, 1, 0, "brown", 0),
            Card(0, 0, 2, 2, 0, "green", 0),
            Card(0, 0, 0, 3, 0, "green", 0),
            Card(0, 2, 1, 0, 0, "green", 0),
            Card(0, 0, 2, 0, 1, "red", 0),
            Card(0, 2, 0, 2, 0, "red", 0),
            Card(0, 3, 0, 0, 0, "red", 0),
            Card(1, 1, 0, 0, 1, "red", 0),
            Card(1, 0, 0, 2, 0, "white", 0),
            Card(0, 0, 0, 0, 4, "white", 1),
            Card(1, 0, 2, 0, 2, "white", 0),
            Card(1, 3, 1, 0, 0, "white", 0),
            Card(1, 1, 0, 1, 1, "blue", 0),
            Card(0, 0, 4, 0, 0, "brown", 1),
            Card(1, 0, 0, 3, 1, "brown", 0),
            Card(1, 2, 1, 0, 1, "red", 0),
            Card(0, 4, 0, 0, 0, "red", 1),
            Card(0, 0, 3, 0, 0, "white", 0),
            Card(1, 0, 1, 1, 2, "white", 0),
            Card(2, 0, 1, 2, 0, "green", 0),
            Card(4, 0, 0, 0, 0, "green", 1),
            Card(0, 1, 3, 0, 1, "green", 0),
            Card(0, 1, 2, 1, 1, "brown", 0),
            Card(0, 0, 0, 1, 2, "brown", 0),
            Card(0, 1, 1, 1, 1, "brown", 0),
            Card(0, 0, 1, 1, 3, "blue", 0),
            Card(3, 0, 0, 0, 0, "blue", 0),
            Card(2, 0, 0, 0, 2, "blue", 0),
            Card(0, 2, 0, 0, 2, "brown", 0),
            Card(2, 1, 0, 0, 0, "blue", 0),
            Card(1, 1, 0, 2, 1, "blue", 0)
        ],  
        1: [
            Card(3, 0, 0, 5, 0, "white", 2),
            Card(0, 5, 3, 0, 0, "blue", 2),
            Card(0, 6, 0, 0, 0, "white", 3),
            Card(0, 0, 0, 0, 6, "green", 3),
            Card(2, 2, 3, 0, 0, "green", 1),
            Card(0, 1, 4, 0, 2, "red", 2),
            Card(0, 0, 0, 5, 0, "white", 2),
            Card(0, 0, 1, 2, 4, "brown", 2),
            Card(5, 0, 0, 0, 0, "red", 2),
            Card(0, 0, 2, 3, 2, "blue", 1),
            Card(5, 3, 0, 0, 0, "red", 2),
            Card(4, 2, 0, 1, 0, "blue", 2),
            Card(0, 0, 0, 0, 5, "green", 2),
            Card(0, 2, 3, 3, 0, "white", 1),
            Card(0, 0, 0, 3, 5, "brown", 2),
            Card(0, 0, 0, 6, 0, "red", 3),
            Card(0, 0, 5, 0, 0, "blue", 2),
            Card(0, 0, 5, 0, 3, "green", 2),
            Card(0, 3, 2, 0, 2, "brown", 1),
            Card(6, 0, 0, 0, 0, "brown", 3),
            Card(0, 6, 0, 0, 0, "blue", 3),
            Card(2, 3, 0, 0, 3, "brown", 1),
            Card(2, 0, 0, 4, 1, "white", 2),
            Card(1, 4, 2, 0, 0, "green", 2),
            Card(0, 3, 0, 3, 2, "green", 1),
            Card(3, 0, 3, 2, 0, "red", 1),
            Card(3, 2, 0, 2, 0, "red", 1),
            Card(2, 0, 0, 2, 3, "white", 1),
            Card(3, 0, 2, 0, 3, "blue", 1),
            Card(0, 5, 0, 0, 0, "brown", 2)
        ],
        2: [
            Card(0, 0, 0, 7, 0, "brown", 4),
            Card(7, 0, 0, 0, 0, "white", 4),
            Card(6, 3, 0, 3, 0, "white", 4),
            Card(3, 0, 0, 6, 3, "brown", 4),
            Card(0, 0, 0, 0, 7, "red", 4),
            Card(3, 0, 3, 5, 3, "white", 3),
            Card(0, 3, 3, 3, 5, "brown", 3),
            Card(0, 3, 6, 0, 3, "green", 4),
            Card(0, 0, 3, 3, 6, "red", 4),
            Card(0, 0, 7, 0, 3, "green", 5),
            Card(7, 3, 0, 0, 0, "white", 5),
            Card(5, 3, 0, 3, 3, "blue", 3),
            Card(3, 0, 0, 7, 0, "brown", 5),
            Card(0, 7, 0, 0, 0, "blue", 4),
            Card(3, 3, 5, 0, 3, "red", 3),
            Card(0, 0, 7, 0, 0, "green", 4),
            Card(0, 7, 3, 0, 0, "blue", 5),
            Card(3, 6, 3, 0, 0, "blue", 4),
            Card(0, 0, 0, 3, 7, "red", 5),
            Card(3, 5, 3, 3, 0, "green", 3)
        ]
        }
        for deck in decks.values():
            self.rng.shuffle(deck)
        return decks
    def _init_cardSlotList(self):
        return [[CardSlot(Card(0,0,0,0,0,"NA",0), 1),
                CardSlot(Card(0,0,0,0,0,"NA",0), 1),
                CardSlot(Card(0,0,0,0,0,"NA",0), 1),
                CardSlot(Card(0,0,0,0,0,"NA",0), 1)],
                
                [CardSlot(Card(0,0,0,0,0,"NA",0), 2),
                CardSlot(Card(0,0,0,0,0,"NA",0), 2),
                CardSlot(Card(0,0,0,0,0,"NA",0), 2),
                CardSlot(Card(0,0,0,0,0,"NA",0), 2)],
                
                [CardSlot(Card(0,0,0,0,0,"NA",0), 3),
                CardSlot(Card(0,0,0,0,0,"NA",0), 3),
                CardSlot(Card(0,0,0,0,0,"NA",0), 3),
                CardSlot(Card(0,0,0,0,0,"NA",0), 3)]]
        
    
    def step(self, action, color1 = 0, color2 = 0, color3 = 0):
        self.t += 1
        
        #to buy a card from the cardslots
        if action < 12:
            self.buyCard(action)
        elif action == 12:
            self.take2(color1)
        elif action == 13:
            self.take3(color1, color2, color3)
        elif action <= 25:
            self.reserveCard(action-14)
        elif action <= 28:
            self.buyReserve(action-26)
        self.checkNobles()
        
        self.vp = 0
        
    def drawCard(self, tier, slot):
        deck = self.decks[tier]
        if len(deck) != 0:
            self.cardSlotList[tier][slot].card = self.decks[tier][0]
            self.decks[tier].pop(0)
        else:
            self.cardSlotList[tier][slot].card = Card(0, 0, 0, 0, 0, "NA", 0)    
        
    def buyCard(self, cardSlotIndex):
        colorList = ["brown", "white", "blue", "red", "green"]
        tier, slot = divmod(cardSlotIndex, 4)
        for i, color in enumerate(colorList):
            cost = getattr(self.cardSlotList[tier][slot].card, f"{color}_cost")
            bonus = len(self.player[0].bonuses[i])
            price = max(0, cost - bonus)
            
            
            
            
            if self.player[0].gems[i] >= price:
                self.player[0].gems[i] -= price
            else:
                self.player[0].gems[5] -= (price - self.player[0].gems[i])
                self.player[0].gems[i] = 0
        self.player[0].bonuses[colorList.index(self.cardSlotList[tier][slot].card.card_color)].append(self.cardSlotList[tier][slot].card)
        self.player[0].VP = self.player[0].VP + self.cardSlotList[tier][slot].card.victory_points
        
        self.drawCard(tier, slot)
    def take2(self, colorIndex):
        self.player[0].gems[colorIndex] = self.player[0].gems[colorIndex] + 2
        self.gemPiles[colorIndex] = self.gemPiles[colorIndex] - 2
        
    def take3(self, colorIndex1, colorIndex2, colorIndex3):
        self.gemPiles[colorIndex1] = self.gemPiles[colorIndex1] - 1
        self.player[0].gems[colorIndex1] = self.player[0].gems[colorIndex1] + 1
        
        self.gemPiles[colorIndex2] = self.gemPiles[colorIndex2] - 1
        self.player[0].gems[colorIndex2] = self.player[0].gems[colorIndex2] + 1
        
        self.gemPiles[colorIndex3] = self.gemPiles[colorIndex3] - 1
        self.player[0].gems[colorIndex3] = self.player[0].gems[colorIndex3] + 1
        
    def reserveCard(self, cardSlotIndex):
        tier, slot = divmod(cardSlotIndex, 4)
        if len(self.player[0].reserve) < 3:
            self.player[0].reserve.append(self.cardSlotList[tier][slot].card)
            if self.gemPiles[5] > 0:
                self.player[0].gems[5] = self.player[0].gems[5] + 1
                self.gemPiles[5] = self.gemPiles[5] - 1
            
            self.drawCard(tier, slot)
    
    def buyReserve(self, reserveIndex):
        self.player[0].gems[0] = self.player[0].gems[0] - self.player[0].reserve[reserveIndex].brown_cost
        self.player[0].gems[1] = self.player[0].gems[1] - self.player[0].reserve[reserveIndex].white_cost
        self.player[0].gems[2] = self.player[0].gems[2] - self.player[0].reserve[reserveIndex].blue_cost
        self.player[0].gems[3] = self.player[0].gems[3] - self.player[0].reserve[reserveIndex].red_cost
        self.player[0].gems[4] = self.player[0].gems[4] - self.player[0].reserve[reserveIndex].green_cost
        color = self.player[0].reserve[reserveIndex].card_color
        colorList = ["brown", "white", "blue", "red", "green"]
        self.player[0].bonuses[colorList.index(color)].append(self.player[0].reserve[reserveIndex])
        self.player[0].VP = self.player[0].VP + self.player[0].reserve[reserveIndex].victory_points
        self.player[0].reserve.pop(reserveIndex)
        
    def checkNobles(self):
        
        for i in range(2):
            if self.nobles[i].card.victory_points != 0:
                if len(self.player[0].bonuses[0]) >= self.nobles[i].card.brown_cost and len(self.player[0].bonuses[1]) >= self.nobles[i].card.white_cost and  len(self.player[0].bonuses[2]) >= self.nobles[i].card.blue_cost and len(self.player[0].bonuses[3]) >= self.nobles[i].card.red_cost and len(self.player[0].bonuses[4]) >= self.nobles[i].card.green_cost:
                    self.player[0].VP = self.player[0].VP + self.nobles[i].card.victory_points
                    self.nobles[i].card = Card(0, 0, 0, 0, 0, "NA", 0)
        
    def check_legality(self, index, colorList):
        colorListSorted = sorted(colorList, reverse=True)
        if index < 12:
            return self.canBuy(index)
        elif index == 12:
            return self.canTake2Specific(colorList.index(colorListSorted[0]))
        elif index == 13:
            return self.canTake3Specific(colorList.index(colorListSorted[0]), colorList.index(colorListSorted[1]), colorList.index(colorListSorted[2]))
        elif index <= 25:
            return True
        elif index <= 28:
            reserveIndex = index - 26
            if reserveIndex >= len(self.player[0].reserve):
                return False
            return self.canBuyReserve(reserveIndex)
        else:
            return False
        
    def canBuy(self, cardSlotIndex):
        tier, slot = divmod(cardSlotIndex, 4)
        if self.cardSlotList[tier][slot].card.card_color == "NA":
            return False
        else:
            card = self.cardSlotList[tier][slot].card
            colorList = ["brown", "white", "blue", "red", "green"]
            gold_needed = 0
            for i, color in enumerate(colorList):
                cost = getattr(card, f"{color}_cost")
                bonus = len(self.player[0].bonuses[i])
                price = max(0, cost - bonus - self.player[0].gems[i])
                gold_needed = gold_needed + price
            if gold_needed <= self.player[0].gems[5]:
                return True
            else:
                return False
            
    def canTake2Specific(self, gem_Index):
        if self.gemPiles[gem_Index] >= 4:
            return True
        else:
            return False
            
    def canTake3Specific(self, gem_Index1, gem_Index2, gem_Index3):
        if self.gemPiles[gem_Index1] >= 1:
            if self.gemPiles[gem_Index2] >= 1:
                if self.gemPiles[gem_Index3] >= 1:
                    return True
        
        return False
            
    def canBuyReserve(self, reserveIndex):
        if self.player[0].reserve[reserveIndex].card_color == "NA":
            return False
        else:
            card = self.player[0].reserve[reserveIndex]
            colorList = ["brown", "white", "blue", "red", "green"]
            gold_needed = 0
            for i, color in enumerate(colorList):
                cost = getattr(card, f"{color}_cost")
                bonus = len(self.player[0].bonuses[i])
                price = max(0, cost - bonus - self.player[0].gems[i])
                gold_needed = gold_needed + price
            if gold_needed <= self.player[0].gems[5]:
                return True
            else:
                return False
            
    def get_scaled_state(self):
        colorList = ["brown", "white", "blue", "red", "green"]
        state = [1]
        
        cardSlotDetiered = [self.cardSlotList[0][0], self.cardSlotList[0][1], 
                            self.cardSlotList[0][2], self.cardSlotList[0][3],
                            
                            self.cardSlotList[1][0], self.cardSlotList[1][1], 
                            self.cardSlotList[1][2], self.cardSlotList[1][3],
                            
                            self.cardSlotList[2][0], self.cardSlotList[2][1], 
                            self.cardSlotList[2][2], self.cardSlotList[2][3]]
        
        for cardslot in cardSlotDetiered:
            for n, color in enumerate(colorList):
                state.append(getattr(cardslot.card, f"{color}_cost")/7)
            colorFactored = [0,0,0,0,0]
            if cardslot.card.card_color != "NA":
                colorFactored[colorList.index(cardslot.card.card_color)] = 1
            state.extend(colorFactored)
            state.append(cardslot.card.victory_points/15)
            
        for n in range(len(self.player[0].reserve)):
            state.append(self.player[0].reserve[n].brown_cost/7)
            state.append(self.player[0].reserve[n].white_cost/7)
            state.append(self.player[0].reserve[n].blue_cost/7)
            state.append(self.player[0].reserve[n].red_cost/7)
            state.append(self.player[0].reserve[n].green_cost/7)
            colorFactored = [0,0,0,0,0]
            if self.player[0].reserve[n].card_color != "NA":
                colorFactored[colorList.index(self.player[0].reserve[n].card_color)] = 1
            state.extend(colorFactored)
            state.append(self.player[0].reserve[n].victory_points/15)
        for n in range(3 - len(self.player[0].reserve)):
            for j in range(11):
                state.append(0)
        state.append(self.player[0].VP/15)
        for n in range(5):
            state.append(self.player[0].gems[n]/startPile)
        state.append(self.player[0].gems[5]/5)
        for n in range(5):
            state.append(len(self.player[0].bonuses[n])/7)
            
            
        for n in range(len(self.player[1].reserve)):
            state.append(self.player[1].reserve[n].brown_cost/7)
            state.append(self.player[1].reserve[n].white_cost/7)
            state.append(self.player[1].reserve[n].blue_cost/7)
            state.append(self.player[1].reserve[n].red_cost/7)
            state.append(self.player[1].reserve[n].green_cost/7)
            colorFactored = [0,0,0,0,0]
            colorFactored[colorList.index(self.player[1].reserve[n].card_color)] = 1
            for j in range(5):
                state.append(colorFactored[j])
            state.append(self.player[1].reserve[n].victory_points/15)
        for n in range(3 - len(self.player[1].reserve)):
            for j in range(11):
                state.append(0)
        state.append(self.player[1].VP/15)
        for n in range(5):
            state.append(self.player[1].gems[n]/startPile)
        state.append(self.player[1].gems[5]/5)
        for n in range(5):
            state.append(len(self.player[1].bonuses[n])/7)
        
        for n in range(len(self.player[2].reserve)):
            state.append(self.player[2].reserve[n].brown_cost/7)
            state.append(self.player[2].reserve[n].white_cost/7)
            state.append(self.player[2].reserve[n].blue_cost/7)
            state.append(self.player[2].reserve[n].red_cost/7)
            state.append(self.player[2].reserve[n].green_cost/7)
            colorFactored = [0,0,0,0,0]
            colorFactored[colorList.index(self.player[2].reserve[n].card_color)] = 1
            for j in range(5):
                state.append(colorFactored[j])
            state.append(self.player[2].reserve[n].victory_points/15)
        for n in range(3 - len(self.player[2].reserve)):
            for j in range(11):
                state.append(0)
        state.append(self.player[2].VP/15)
        for n in range(5):
            state.append(self.player[2].gems[n]/startPile)
        state.append(self.player[2].gems[5]/5)
        for n in range(5):
            state.append(len(self.player[2].bonuses[n])/7)
        
        for n in range(len(self.player[3].reserve)):
            state.append(self.player[3].reserve[n].brown_cost/7)
            state.append(self.player[3].reserve[n].white_cost/7)
            state.append(self.player[3].reserve[n].blue_cost/7)
            state.append(self.player[3].reserve[n].red_cost/7)
            state.append(self.player[3].reserve[n].green_cost/7)
            colorFactored = [0,0,0,0,0]
            colorFactored[colorList.index(self.player[3].reserve[n].card_color)] = 1
            for j in range(5):
                state.append(colorFactored[j])
            state.append(self.player[3].reserve[n].victory_points/15)
        for n in range(3 - len(self.player[3].reserve)):
            for j in range(11):
                state.append(0)
        state.append(self.player[3].VP/15)
        for n in range(5):
            state.append(self.player[3].gems[n]/startPile)
        state.append(self.player[3].gems[5]/5)
        for n in range(5):
            state.append(len(self.player[3].bonuses[n])/7)
            
            
        state.append(brPile/startPile)
        state.append(wPile/startPile)
        state.append(blPile/startPile)
        state.append(rPile/startPile)
        state.append(gPile/startPile)
        state.append((resPile/5))
        
        for nob in self.nobles:
            state.append(nob.card.brown_cost/4)
            state.append(nob.card.white_cost/4)
            state.append(nob.card.blue_cost/4)
            state.append(nob.card.red_cost/4)
            state.append(nob.card.green_cost/4)
        state.append(self.t/100)
        return state
        
        #action determines which game action the ai will take, and the color variables
        #determine which color piles the ai will take from if it chooses to take from
        #a color pile
    def skip(self):
        self.t += 1
    
    def get_fitness(self):
       fitness = self.player[0].VP
       #fitness += 0.05 * sum(len(b) for b in self.player[0].bonuses)
       return fitness
    
    
    
    
    
    
    
    
    