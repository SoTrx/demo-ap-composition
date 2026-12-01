from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .dataset_ref import DatasetRef
    from .suggested_parameter import SuggestedParameter
    from .task_resolution import TaskResolution

@dataclass
class VerbosePlan(AdditionalDataHolder, Parsable):
    """
    How the plan was made. For debugging and UIs: nothing here is needed to run it.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The used_magic_operator property
    used_magic_operator: Optional[bool] = False
    # The datasets property
    datasets: Optional[list[DatasetRef]] = None
    # The values in `state`, one entry per input, with its type and default.
    instantiation_parameters: Optional[list[SuggestedParameter]] = None
    # Why the matchmaker chose these APs.
    reasoning: Optional[str] = None
    # The APs composed into the plan, in order, with the role of each.
    steps: Optional[list[TaskResolution]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VerbosePlan:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VerbosePlan
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VerbosePlan()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .dataset_ref import DatasetRef
        from .suggested_parameter import SuggestedParameter
        from .task_resolution import TaskResolution

        from .dataset_ref import DatasetRef
        from .suggested_parameter import SuggestedParameter
        from .task_resolution import TaskResolution

        fields: dict[str, Callable[[Any], None]] = {
            "datasets": lambda n : setattr(self, 'datasets', n.get_collection_of_object_values(DatasetRef)),
            "instantiation_parameters": lambda n : setattr(self, 'instantiation_parameters', n.get_collection_of_object_values(SuggestedParameter)),
            "reasoning": lambda n : setattr(self, 'reasoning', n.get_str_value()),
            "steps": lambda n : setattr(self, 'steps', n.get_collection_of_object_values(TaskResolution)),
            "used_magic_operator": lambda n : setattr(self, 'used_magic_operator', n.get_bool_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("datasets", self.datasets)
        writer.write_collection_of_object_values("instantiation_parameters", self.instantiation_parameters)
        writer.write_str_value("reasoning", self.reasoning)
        writer.write_collection_of_object_values("steps", self.steps)
        writer.write_bool_value("used_magic_operator", self.used_magic_operator)
        writer.write_additional_data_value(self.additional_data)
    

