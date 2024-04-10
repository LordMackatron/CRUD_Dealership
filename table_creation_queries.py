create_coupe_table = """
create table Coupe_Models(
    VIN char(17) not null,
    Make char(20) not null,
    Model char(30) not null,
    Price integer not null,
    Milage integer not null
    );
"""

create_sedan_table = """
create table Sedan_Models(
    VIN char(17) not null,
    Make char(20) not null,
    Model char(30) not null,
    Price integer not null,
    Milage integer not null
    );
"""

create_truck_suv_table = """
create table Truck_SUV_Models(
    VIN char(17) not null,
    Make char(20) not null,
    Model char(30) not null,
    Price integer not null,
    Milage integer not null
    );
"""

create_dealership_staff_table = """
create table Dealership_Staff(
    Name varchar(100) not null,
    Position char(50) not null,
    Years_Of_Experience integer not null,
    Salary integer not null
    );
"""

