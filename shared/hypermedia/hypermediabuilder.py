from typing import Union, List, Dict


class HypermediaBuilder:
    SUPPORTED_ACTIONS = {
        "self": lambda r, id: {"href": f"/{r}/{id}", "method": "GET"},
        "update": lambda r, id: {"href": f"/{r}/{id}", "method": "PATCH"},
        "delete": lambda r, id: {"href": f"/{r}/{id}", "method": "DELETE"},
        "list": lambda r, _: {"href": f"/{r}", "method": "GET"},
        "create": lambda r, _: {"href": f"/{r}", "method": "POST"},
    }

    @classmethod
    def build(
        cls, resource_name: str, resource_id: Union[str, int], actions: List[str]
    ) -> Dict[str, Dict[str, str]]:

        links = {}

        for action in actions:
            builder = cls.SUPPORTED_ACTIONS.get(action)
            if builder:
                links[action] = builder(resource_name, resource_id)

        return links
