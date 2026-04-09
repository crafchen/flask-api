from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class STAnnualExports:
    ID: int
    SKUCode: Optional[str] = None
    QtyPCS: Optional[float] = None
    UnitPrice: Optional[float] = None
    Amount: Optional[float] = None
    Invoice: Optional[str] = None
    PurchaseOrder: Optional[str] = None
    Carrier: Optional[str] = None
    ETD_CTG: Optional[datetime] = None
    DateBL: Optional[datetime] = None
    Destination: Optional[str] = None
    BillOfLoading: Optional[str] = None
    QtyPackingCTN: Optional[float] = None
    Container: Optional[str] = None
    Week: Optional[str] = None
    DateDue: Optional[datetime] = None
    Range: Optional[str] = None
    Brand: Optional[str] = None
    ProdOrder: Optional[str] = None
    StyleCD: Optional[str] = None
    StyleName: Optional[str] = None
    Color: Optional[str] = None
    FOB: Optional[float] = None
    SAM: Optional[float] = None
    LayoutBalEff: Optional[float] = None
    Factory: Optional[float] = None
    CMT: Optional[float] = None
    AmtCMT: Optional[float] = None
    CostMat: Optional[float] = None
    CostMatFreight: Optional[float] = None
    MU: Optional[float] = None
    CostProductFreight: Optional[float] = None
    Remarks: Optional[str] = None
    SpecialWorkTime: Optional[float] = None
    Version: Optional[str] = None
    Year: Optional[str] = None

@dataclass
class STBasicStockDUGI_Lists:
    BasicStockDUGINo: int
    BasicStockDUID: str
    DateDUGI: datetime
    RCD: Optional[str] = None
    QtyDUGI: float = 0.0
    ProdInstCD: Optional[str] = None
    Remark: Optional[str] = None
    CreatedBy: Optional[int] = None
    CreatedOn: Optional[datetime] = None
    UpdatedBy: Optional[int] = None
    UpdatedOn: Optional[datetime] = None

@dataclass
class STBasicStockDUs:
    ID: int
    BasicStockDUID: str
    IssuedYear: Optional[str] = None
    IssuedMonth: Optional[str] = None
    CloseYear: Optional[str] = None
    CloseMonth: Optional[str] = None
    StartYear: Optional[str] = None
    StartMonth: Optional[str] = None
    MatCD: Optional[str] = None
    Unit: Optional[str] = None
    Qty: float = 0.0
    Amount: float = 0.0
    Remark: Optional[str] = None
    CreatedBy: Optional[int] = None
    CreatedOn: Optional[datetime] = None
    UpdatedBy: Optional[int] = None
    UpdatedOn: Optional[datetime] = None

@dataclass
class STBasicStocks:
    ID: int
    BasicStockCD: Optional[str] = None
    CloseYear: Optional[str] = None
    CloseMonth: Optional[str] = None
    StartYear: Optional[str] = None
    StartMonth: Optional[str] = None
    MatCD: Optional[str] = None
    Unit: Optional[str] = None
    Qty: float = 0.0
    Remark: Optional[str] = None
    CreatedBy: Optional[int] = None
    CreatedOn: Optional[datetime] = None
    UpdatedBy: Optional[int] = None
    UpdatedOn: Optional[datetime] = None

@dataclass
class STBreakdownLists:
    BreakdownNo: int
    ID: int
    SerialNo: Optional[int] = None
    PartsName: Optional[str] = None
    OperationSeq: Optional[str] = None
    OperationDesc: Optional[str] = None
    TypeOfMachine: Optional[str] = None
    SAM: float = 0.0
    RealSAM: Optional[float] = None

@dataclass
class STBreakdownSheetFileNames:
    ID: int
    FolderName: Optional[str] = None
    FileName: Optional[str] = None
    StyleName: Optional[str] = None
    Year: Optional[str] = None