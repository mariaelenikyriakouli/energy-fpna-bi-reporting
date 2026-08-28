-- Financial reporting star schema (portable SQL example)

CREATE TABLE DimAccount (
    AccountCode VARCHAR(10) PRIMARY KEY,
    Account VARCHAR(100) NOT NULL,
    PnLGroup VARCHAR(30) NOT NULL,
    PnLSection VARCHAR(50) NOT NULL,
    DisplayOrder INT NOT NULL
);

CREATE TABLE DimBusinessUnit (
    BusinessUnitKey INT PRIMARY KEY,
    BusinessUnit VARCHAR(100) NOT NULL,
    BUCode VARCHAR(10) NOT NULL
);

CREATE TABLE DimRegion (
    RegionKey INT PRIMARY KEY,
    Region VARCHAR(100) NOT NULL
);

CREATE TABLE DimCostCenter (
    CostCenterKey INT PRIMARY KEY,
    CostCenter VARCHAR(100) NOT NULL,
    CostCenterCode VARCHAR(20) NOT NULL
);

CREATE TABLE FactFinancials (
    TransactionID VARCHAR(30) PRIMARY KEY,
    DateKey INT NOT NULL,
    Scenario VARCHAR(20) NOT NULL,
    BusinessUnitKey INT NOT NULL,
    RegionKey INT NOT NULL,
    CostCenterKey INT NOT NULL,
    AccountCode VARCHAR(10) NOT NULL,
    AmountEUR DECIMAL(18,2) NOT NULL
);
