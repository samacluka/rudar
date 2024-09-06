from collections import defaultdict

def map_by_id(items):
    return {item.id: item for item in items}

def group_by_fk(items, fkField):
    foreign_key_map = defaultdict(list)
    for item in items:
        foreign_key_map[getattr(item, fkField)].append(item)
    return foreign_key_map
