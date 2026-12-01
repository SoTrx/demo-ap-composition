from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .analytical_pattern import AnalyticalPattern
    from .plan_result_state import PlanResult_state
    from .verbose_plan import VerbosePlan

@dataclass
class PlanResult(AdditionalDataHolder, Parsable):
    """
    The AP produced by the planner and the values to run it with.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The ap property
    ap: Optional[AnalyticalPattern] = None
    # The state property
    state: Optional[PlanResult_state] = None
    # The verbose_plan property
    verbose_plan: Optional[VerbosePlan] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PlanResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PlanResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PlanResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .analytical_pattern import AnalyticalPattern
        from .plan_result_state import PlanResult_state
        from .verbose_plan import VerbosePlan

        from .analytical_pattern import AnalyticalPattern
        from .plan_result_state import PlanResult_state
        from .verbose_plan import VerbosePlan

        fields: dict[str, Callable[[Any], None]] = {
            "ap": lambda n : setattr(self, 'ap', n.get_object_value(AnalyticalPattern)),
            "state": lambda n : setattr(self, 'state', n.get_object_value(PlanResult_state)),
            "verbose_plan": lambda n : setattr(self, 'verbose_plan', n.get_object_value(VerbosePlan)),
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
        writer.write_object_value("ap", self.ap)
        writer.write_object_value("state", self.state)
        writer.write_object_value("verbose_plan", self.verbose_plan)
        writer.write_additional_data_value(self.additional_data)
    

