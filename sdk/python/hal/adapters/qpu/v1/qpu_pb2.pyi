# Copyright 2026 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

from hal.adapters.common.v1 import common_pb2 as _common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class QpuState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    QPU_STATE_UNSPECIFIED: _ClassVar[QpuState]
    QPU_STATE_IDLE: _ClassVar[QpuState]
    QPU_STATE_INITIALIZING: _ClassVar[QpuState]
    QPU_STATE_CALIBRATING: _ClassVar[QpuState]
    QPU_STATE_READY: _ClassVar[QpuState]
    QPU_STATE_RUNNING: _ClassVar[QpuState]
    QPU_STATE_DEGRADED: _ClassVar[QpuState]
    QPU_STATE_FAULT: _ClassVar[QpuState]
    QPU_STATE_DEINITIALIZING: _ClassVar[QpuState]

class JobState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    JOB_STATE_UNSPECIFIED: _ClassVar[JobState]
    JOB_STATE_QUEUED: _ClassVar[JobState]
    JOB_STATE_RUNNING: _ClassVar[JobState]
    JOB_STATE_COMPLETED: _ClassVar[JobState]
    JOB_STATE_FAILED: _ClassVar[JobState]
    JOB_STATE_CANCELLING: _ClassVar[JobState]
    JOB_STATE_CANCELLED: _ClassVar[JobState]
    JOB_STATE_PARTIAL: _ClassVar[JobState]

class JobErrorCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    JOB_ERROR_CODE_UNSPECIFIED: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_VALIDATION: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_TIMEOUT: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_HARDWARE: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_BUDGET: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_CANCELLED: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_PROVIDER: _ClassVar[JobErrorCode]
    JOB_ERROR_CODE_UNKNOWN: _ClassVar[JobErrorCode]
QPU_STATE_UNSPECIFIED: QpuState
QPU_STATE_IDLE: QpuState
QPU_STATE_INITIALIZING: QpuState
QPU_STATE_CALIBRATING: QpuState
QPU_STATE_READY: QpuState
QPU_STATE_RUNNING: QpuState
QPU_STATE_DEGRADED: QpuState
QPU_STATE_FAULT: QpuState
QPU_STATE_DEINITIALIZING: QpuState
JOB_STATE_UNSPECIFIED: JobState
JOB_STATE_QUEUED: JobState
JOB_STATE_RUNNING: JobState
JOB_STATE_COMPLETED: JobState
JOB_STATE_FAILED: JobState
JOB_STATE_CANCELLING: JobState
JOB_STATE_CANCELLED: JobState
JOB_STATE_PARTIAL: JobState
JOB_ERROR_CODE_UNSPECIFIED: JobErrorCode
JOB_ERROR_CODE_VALIDATION: JobErrorCode
JOB_ERROR_CODE_TIMEOUT: JobErrorCode
JOB_ERROR_CODE_HARDWARE: JobErrorCode
JOB_ERROR_CODE_BUDGET: JobErrorCode
JOB_ERROR_CODE_CANCELLED: JobErrorCode
JOB_ERROR_CODE_PROVIDER: JobErrorCode
JOB_ERROR_CODE_UNKNOWN: JobErrorCode

class Program(_message.Message):
    __slots__ = ("format", "content", "content_uri", "config_json")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_URI_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    format: str
    content: bytes
    content_uri: str
    config_json: str
    def __init__(self, format: _Optional[str] = ..., content: _Optional[bytes] = ..., content_uri: _Optional[str] = ..., config_json: _Optional[str] = ...) -> None: ...

class ProgramResult(_message.Message):
    __slots__ = ("program_index", "result_format", "result_json", "raw_data", "raw_data_format", "result_uri", "error_code", "error_message")
    PROGRAM_INDEX_FIELD_NUMBER: _ClassVar[int]
    RESULT_FORMAT_FIELD_NUMBER: _ClassVar[int]
    RESULT_JSON_FIELD_NUMBER: _ClassVar[int]
    RAW_DATA_FIELD_NUMBER: _ClassVar[int]
    RAW_DATA_FORMAT_FIELD_NUMBER: _ClassVar[int]
    RESULT_URI_FIELD_NUMBER: _ClassVar[int]
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    program_index: int
    result_format: str
    result_json: str
    raw_data: bytes
    raw_data_format: str
    result_uri: str
    error_code: JobErrorCode
    error_message: str
    def __init__(self, program_index: _Optional[int] = ..., result_format: _Optional[str] = ..., result_json: _Optional[str] = ..., raw_data: _Optional[bytes] = ..., raw_data_format: _Optional[str] = ..., result_uri: _Optional[str] = ..., error_code: _Optional[_Union[JobErrorCode, str]] = ..., error_message: _Optional[str] = ...) -> None: ...

class GetProductInfoRequest(_message.Message):
    __slots__ = ("product_id", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class GetProductInfoResponse(_message.Message):
    __slots__ = ("serial_number", "product_code", "software_version", "vendor", "num_qubits", "modality")
    SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_CODE_FIELD_NUMBER: _ClassVar[int]
    SOFTWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    VENDOR_FIELD_NUMBER: _ClassVar[int]
    NUM_QUBITS_FIELD_NUMBER: _ClassVar[int]
    MODALITY_FIELD_NUMBER: _ClassVar[int]
    serial_number: str
    product_code: str
    software_version: str
    vendor: str
    num_qubits: int
    modality: str
    def __init__(self, serial_number: _Optional[str] = ..., product_code: _Optional[str] = ..., software_version: _Optional[str] = ..., vendor: _Optional[str] = ..., num_qubits: _Optional[int] = ..., modality: _Optional[str] = ...) -> None: ...

class GetCapabilitiesRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class GetCapabilitiesResponse(_message.Message):
    __slots__ = ("supported_program_formats", "capabilities_version", "capabilities_json")
    SUPPORTED_PROGRAM_FORMATS_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_VERSION_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_JSON_FIELD_NUMBER: _ClassVar[int]
    supported_program_formats: _containers.RepeatedScalarFieldContainer[str]
    capabilities_version: str
    capabilities_json: str
    def __init__(self, supported_program_formats: _Optional[_Iterable[str]] = ..., capabilities_version: _Optional[str] = ..., capabilities_json: _Optional[str] = ...) -> None: ...

class GetCharacterizationsRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class GetCharacterizationsResponse(_message.Message):
    __slots__ = ("calibration_id", "calibrated_at", "calibration_json")
    CALIBRATION_ID_FIELD_NUMBER: _ClassVar[int]
    CALIBRATED_AT_FIELD_NUMBER: _ClassVar[int]
    CALIBRATION_JSON_FIELD_NUMBER: _ClassVar[int]
    calibration_id: str
    calibrated_at: str
    calibration_json: str
    def __init__(self, calibration_id: _Optional[str] = ..., calibrated_at: _Optional[str] = ..., calibration_json: _Optional[str] = ...) -> None: ...

class InitializeRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class InitializeResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class DeinitializeRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class DeinitializeResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class GetStatusRequest(_message.Message):
    __slots__ = ("product_id", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class GetStatusResponse(_message.Message):
    __slots__ = ("state", "run_id", "uptime_seconds", "queue_depth", "status_json")
    STATE_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    UPTIME_SECONDS_FIELD_NUMBER: _ClassVar[int]
    QUEUE_DEPTH_FIELD_NUMBER: _ClassVar[int]
    STATUS_JSON_FIELD_NUMBER: _ClassVar[int]
    state: QpuState
    run_id: str
    uptime_seconds: float
    queue_depth: int
    status_json: str
    def __init__(self, state: _Optional[_Union[QpuState, str]] = ..., run_id: _Optional[str] = ..., uptime_seconds: _Optional[float] = ..., queue_depth: _Optional[int] = ..., status_json: _Optional[str] = ...) -> None: ...

class SetConfigRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class SetConfigResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class ValidateProgramRequest(_message.Message):
    __slots__ = ("product_id", "programs", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PROGRAMS_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    programs: _containers.RepeatedCompositeFieldContainer[Program]
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., programs: _Optional[_Iterable[_Union[Program, _Mapping]]] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class ValidateProgramResponse(_message.Message):
    __slots__ = ("valid", "diagnostics_json", "estimate_json")
    VALID_FIELD_NUMBER: _ClassVar[int]
    DIAGNOSTICS_JSON_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_JSON_FIELD_NUMBER: _ClassVar[int]
    valid: bool
    diagnostics_json: str
    estimate_json: str
    def __init__(self, valid: _Optional[bool] = ..., diagnostics_json: _Optional[str] = ..., estimate_json: _Optional[str] = ...) -> None: ...

class RunJobRequest(_message.Message):
    __slots__ = ("product_id", "run_id", "programs", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PROGRAMS_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    run_id: str
    programs: _containers.RepeatedCompositeFieldContainer[Program]
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., run_id: _Optional[str] = ..., programs: _Optional[_Iterable[_Union[Program, _Mapping]]] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class RunJobResponse(_message.Message):
    __slots__ = ("job_id", "state", "message", "response_json")
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_JSON_FIELD_NUMBER: _ClassVar[int]
    job_id: str
    state: JobState
    message: str
    response_json: str
    def __init__(self, job_id: _Optional[str] = ..., state: _Optional[_Union[JobState, str]] = ..., message: _Optional[str] = ..., response_json: _Optional[str] = ...) -> None: ...

class GetJobStatusRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class GetJobStatusResponse(_message.Message):
    __slots__ = ("state", "error_code", "error_message", "status_json")
    STATE_FIELD_NUMBER: _ClassVar[int]
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STATUS_JSON_FIELD_NUMBER: _ClassVar[int]
    state: JobState
    error_code: JobErrorCode
    error_message: str
    status_json: str
    def __init__(self, state: _Optional[_Union[JobState, str]] = ..., error_code: _Optional[_Union[JobErrorCode, str]] = ..., error_message: _Optional[str] = ..., status_json: _Optional[str] = ...) -> None: ...

class GetJobResultRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class GetJobResultResponse(_message.Message):
    __slots__ = ("state", "results", "error_code", "error_message", "metadata_json")
    STATE_FIELD_NUMBER: _ClassVar[int]
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    METADATA_JSON_FIELD_NUMBER: _ClassVar[int]
    state: JobState
    results: _containers.RepeatedCompositeFieldContainer[ProgramResult]
    error_code: JobErrorCode
    error_message: str
    metadata_json: str
    def __init__(self, state: _Optional[_Union[JobState, str]] = ..., results: _Optional[_Iterable[_Union[ProgramResult, _Mapping]]] = ..., error_code: _Optional[_Union[JobErrorCode, str]] = ..., error_message: _Optional[str] = ..., metadata_json: _Optional[str] = ...) -> None: ...

class CancelJobRequest(_message.Message):
    __slots__ = ("product_id", "config_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    config_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., config_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class CancelJobResponse(_message.Message):
    __slots__ = ("state", "message")
    STATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    state: JobState
    message: str
    def __init__(self, state: _Optional[_Union[JobState, str]] = ..., message: _Optional[str] = ...) -> None: ...

class TriggerEventRequest(_message.Message):
    __slots__ = ("product_id", "run_id", "event_type", "payload_json", "resource_type")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_JSON_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    run_id: str
    event_type: str
    payload_json: str
    resource_type: str
    def __init__(self, product_id: _Optional[str] = ..., run_id: _Optional[str] = ..., event_type: _Optional[str] = ..., payload_json: _Optional[str] = ..., resource_type: _Optional[str] = ...) -> None: ...

class TriggerEventResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...
