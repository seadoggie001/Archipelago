import copy


class ItemCount:
    def __init__(self, item_name: str, item_count: int):
        self.name:str = item_name
        self.count:int = item_count

    def times(self, value: float):
        self.count = (self.count * value).__floor__()

    def __repr__(self):
        return '{name:' + self.name + ', count:' + str(self.count) + '}'

    @classmethod
    def from_yaml(cls, item):
        return cls(item["name"], int(item["nr"]))

    @classmethod
    def empty(cls):
        return cls("", -1)


class YamlUnlock:

    def __init__(self):
        self.unlock_name: str = ""
        self.unlock_cost: list[ItemCount] = []
        self.max_unlocks: int = 0
        self.parent_unlock: str | None = ""
        self.multi_unlock_cost: list[list[ItemCount]] = []
        self.multi_unlock_factor: float = 2
        self.is_dlc: bool = False

    @classmethod
    def from_yaml(cls, mono):
        unlock = cls()
        unlock.unlock_name = mono["unlockName"]
        unlock.parent_unlock = mono['parentUnlock']
        unlock.unlock_cost = [ItemCount.from_yaml(cost) for cost in mono['unlockCost']['serializeList']]
        unlock.is_dlc = mono["dlc"]
        unlock.max_unlocks = mono["maxUnlockLevel"]
        multi_unlock_cost_list = [unlock_cost for unlock_cost in mono['multiUnlockCost']]
        for multi_cost in multi_unlock_cost_list:
            temp = [ItemCount.from_yaml(cost) for cost in multi_cost['serializeList']]
            unlock.multi_unlock_cost.append(temp)

        return unlock

    def __repr__(self):
        return ('{unlock_name:' + self.unlock_name + ', unlock_cost:' + str(self.unlock_cost) + ', parent_unlock:' +
                str(self.parent_unlock) + '}')


    def get_cost(self, requested: int = 0):
        """
        Gets the cost associated with this level of unlock
        """
        # if there isn't an unlock for the requested
        if requested > self.max_unlocks:
            return [ItemCount.empty()]
        # if it's not a multi-unlock, or it's the first multi-unlock
        if not self.is_multi_unlock() or requested == 0:
            return self.unlock_cost
        num = requested
        count = self.multi_unlock_cost.__len__()
        if count >= num:
            return self.multi_unlock_cost[num - 1]

        # get the list of items that it will cost
        unlock_cost = copy.deepcopy(self.multi_unlock_cost[count - 1])
        # multiply each item by the factor
        for i in range(unlock_cost.__len__()):
            unlock_cost[i].times(self.multi_unlock_factor ** (num - count))
        return unlock_cost

    def is_multi_unlock(self):
        return self.max_unlocks > 1
