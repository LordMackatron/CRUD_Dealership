populate_coupe_table = """
insert into Coupe_Models values
('1G1FK1R67N0124459', 'Chevrolet', 'Camaro ZL1', 72000, 14631),
('SCBCG2ZG7LC079340', 'Bentley', 'Continental GT V8', 189995, 17218),
('1G1YA2D48R5105631', 'Chevrolet', 'Corvette Stingray', 72495, 761),
('ZFF99SLA7P0291377', 'Ferrari', '296 GTB', 399990, 1013),
('WBS63AZ02PCL50211', 'BMW', 'M4 CSL', 128368, 1213),
('WP0AE2A85PS280664', 'Porsche', '718 Cayman GT4 RS', 243988, 972);
"""

populate_sedan_table = """
insert into Sedan_Models values
('SCATD6C09NU209910', 'Rolls-Royce', 'Ghost Black Badge', 367995, 3702),
('W1K6G6KB7RA270508', 'Mercedez-Benz', 'S 580e 4MATIC Sedan', 138655, 1639),
('1G6DY5R65P0610018', 'Cadillac', 'CT5 V Blackwing', 81990, 27826),
('SCBBB7ZH7FC001189', 'Bentley', 'Mulsanne', 112995, 33453),
('SCBBB6ZG6NC097011', 'Bentley', 'Flying Spur W12', 239950, 12957),
('SCA1S684X4UX07332', 'Rolls-Royce', 'Phantom Sedan', 79995, 46849);
"""

populate_truck_suv_table = """
insert into Truck_SUV_Models values
('1FTFW1RG3PFC51147', 'Ford', 'F150 Raptor', 75883, 12940),
('SCBCG2ZG7LC079340', 'Dodge', 'RAM 1500 TRX', 78988, 19159),
('1GT49REY9RF132484', 'GMC', 'Sierra 2500 HD Crew Cab Denali', 92900, 3063),
('W1NYC6BJ4PX475101', 'Mercedes-Benz', 'G 550', 168003, 5583),
('1GYS4CKL0NR261096', 'Cadillac', 'Escalade Premium Luxury', 76955, 22909),
('7PDSGABA8PN004156', 'Rivian', 'R1S Adventure', 81990, 2877);
"""

populate_staff_table = """
insert into Dealership_Staff values
('Geoffrey Bacon', 'Senior Sales Manager', 15, 149625),
('Yolanda Ward', 'Credit Specialist', 9, 92630),
('Otis Freeman', 'Repair Shop Manager', 22, 134352),
('Etsegenat Kebede', 'Receptionist', 2, 40655),
('Daniel Xie', 'Sales Associate', 3, 65432),
('Michael Brewer', 'Sales Associate', 5, 72658),
('Ricardo Estovez', 'Detailer', 5, 55795),
('Grant Parker', 'Repair Specialist', 5, 86345),
('Jorge Hernandez', 'Repair Specialist', 7, 92864),
('Michelle Vick', 'Sales Manager', 10, 131652),
('Adam Hicks', 'Repair Specialist', 15, 95000),
('Steve Getz', 'Custodial Specialist', 6, 38246),
('Amy Nguyen', 'Sales Associate', 1, 46532),
('Jake Yeats', 'Custodial Specialist', 2, 32546),
('Ruben Feinberg', 'Detailer', 4, 51298);
"""