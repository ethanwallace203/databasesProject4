-- Customer
INSERT INTO Customer (Customerid) VALUES (1);
INSERT INTO Customer (Customerid) VALUES (2);
INSERT INTO Customer (Customerid) VALUES (3);
INSERT INTO Customer (Customerid) VALUES (4);
INSERT INTO Customer (Customerid) VALUES (5);
-- Member
INSERT INTO Member (
    Customerid, Name, Email, Phone, Activestatus, Address, Rewardspoints
) VALUES (
    1, 'Alex Moore', 'alex@example.com', '123-456-7890', TRUE, '123 Main St', 0
);
INSERT INTO Member (
    Customerid, Name, Email, Phone, Activestatus, Address, Rewardspoints
) VALUES (
    2,
    'Ethan Wallace',
    'ethan@example.com',
    '513-555-0142',
    TRUE,
    '45 Oak Ave',
    50
);
INSERT INTO Member (
    Customerid, Name, Email, Phone, Activestatus, Address, Rewardspoints
) VALUES (
    3,
    'Chris OConnor',
    'chris@example.com',
    '513-555-0177',
    FALSE,
    '78 Pine Rd',
    120
);
INSERT INTO Member (
    Customerid, Name, Email, Phone, Activestatus, Address, Rewardspoints
) VALUES (
    4,
    'Prince Bagcat',
    'prince@example.com',
    '859-555-0123',
    TRUE,
    '910 Elm St',
    15
);
INSERT INTO Member (
    Customerid, Name, Email, Phone, Activestatus, Address, Rewardspoints
) VALUES (
    5,
    'Kara Schatz',
    'omar@example.com',
    '937-555-0188',
    TRUE,
    '22 Lake Dr',
    300
);
-- Store
INSERT INTO Store (Storeid, Address, Phone) VALUES (
    1, '100 Market St, Cincinnati, OH', '513-555-0101'
);
INSERT INTO Store (Storeid, Address, Phone) VALUES (
    2, '200 Vine St, Cincinnati, OH', '513-555-0102'
);
INSERT INTO Store (Storeid, Address, Phone) VALUES (
    3, '15 River Rd, Covington, KY', '859-555-0103'
);
INSERT INTO Store (Storeid, Address, Phone) VALUES (
    4, '780 Main St, Dayton, OH', '937-555-0104'
);
INSERT INTO Store (Storeid, Address, Phone) VALUES (
    5, '55 High St, Columbus, OH', '614-555-0105'
);
-- Staff
INSERT INTO Staff (
    Staffid, Name, Address, Email, Phone, Age, Hiredate, Jobtitle
) VALUES (
    1,
    'Maria Lopez',
    '12 Birch Ln',
    'maria@muskieco.com',
    '513-555-0201',
    45,
    '2019-03-15',
    'Manager'
);
INSERT INTO Staff (
    Staffid, Name, Address, Email, Phone, Age, Hiredate, Jobtitle
) VALUES (
    2,
    'James Carter',
    '34 Cedar Ct',
    'james@muskieco.com',
    '513-555-0202',
    28,
    '2022-06-01',
    'Cashier'
);
INSERT INTO Staff (
    Staffid, Name, Address, Email, Phone, Age, Hiredate, Jobtitle
) VALUES (
    3,
    'Priya Patel',
    '56 Maple Dr',
    'priya@muskieco.com',
    '859-555-0203',
    31,
    '2021-09-20',
    'Cashier'
);
INSERT INTO Staff (
    Staffid, Name, Address, Email, Phone, Age, Hiredate, Jobtitle
) VALUES (
    4,
    'Tom Nguyen',
    '78 Walnut St',
    'tom@muskieco.com',
    '937-555-0204',
    39,
    '2020-01-10',
    'Assistant Manager'
);
INSERT INTO Staff (
    Staffid, Name, Address, Email, Phone, Age, Hiredate, Jobtitle
) VALUES (
    5,
    'Sara Kim',
    '90 Spruce Ave',
    'sara@muskieco.com',
    '614-555-0205',
    24,
    '2024-02-05',
    'Cashier'
);
-- Product
INSERT INTO Product (Productid, Productname, Buyprice, Sellprice) VALUES (
    1, 'Wireless Mouse', 12.50, 24.99
);
INSERT INTO Product (Productid, Productname, Buyprice, Sellprice) VALUES (
    2, 'USB-C Cable', 2.00, 7.99
);
INSERT INTO Product (Productid, Productname, Buyprice, Sellprice) VALUES (
    3, 'Phone Case', 3.50, 12.99
);
INSERT INTO Product (Productid, Productname, Buyprice, Sellprice) VALUES (
    4, 'Bluetooth Speaker', 25.00, 49.99
);
INSERT INTO Product (Productid, Productname, Buyprice, Sellprice) VALUES (
    5, 'Laptop Stand', 14.00, 29.99
);
-- Transaction
INSERT INTO Transaction (
    Transactionid, Customerid, Staffid, Storeid, Date, Totalamount
) VALUES (1, 1, 2, 1, '2026-03-02', 49.98);
INSERT INTO Transaction (
    Transactionid, Customerid, Staffid, Storeid, Date, Totalamount
) VALUES (2, 2, 3, 3, '2026-03-14', 49.99);
INSERT INTO Transaction (
    Transactionid, Customerid, Staffid, Storeid, Date, Totalamount
) VALUES (3, 3, 5, 5, '2026-04-08', 38.97);
INSERT INTO Transaction (
    Transactionid, Customerid, Staffid, Storeid, Date, Totalamount
) VALUES (4, 4, 2, 2, '2026-05-21', 31.96);
INSERT INTO Transaction (
    Transactionid, Customerid, Staffid, Storeid, Date, Totalamount
) VALUES (5, 5, 3, 4, '2026-06-30', 29.99);
-- TransactionItem
INSERT INTO Transactionitem (Transactionid, Productid, Quantity) VALUES (
    1, 1, 2
);
INSERT INTO Transactionitem (Transactionid, Productid, Quantity) VALUES (
    2, 4, 1
);
INSERT INTO Transactionitem (Transactionid, Productid, Quantity) VALUES (
    3, 3, 3
);
INSERT INTO Transactionitem (Transactionid, Productid, Quantity) VALUES (
    4, 2, 4
);
INSERT INTO Transactionitem (Transactionid, Productid, Quantity) VALUES (
    5, 5, 1
);
-- Discount
INSERT INTO Discount (Productid, Discountinfo, Datevalidity) VALUES (
    1, '10% off wireless mouse', '2026-12-31'
);
INSERT INTO Discount (Productid, Discountinfo, Datevalidity) VALUES (
    2, 'Buy one get one 50% off', '2026-11-30'
);
INSERT INTO Discount (Productid, Discountinfo, Datevalidity) VALUES (
    3, '$2 off phone cases', '2026-12-15'
);
INSERT INTO Discount (Productid, Discountinfo, Datevalidity) VALUES (
    4, '15% off bluetooth speaker', '2027-01-15'
);
INSERT INTO Discount (Productid, Discountinfo, Datevalidity) VALUES (
    5, '5% off laptop stand', '2026-10-31'
);
-- Stock
INSERT INTO Stock (Storeid, Productid, Quantity) VALUES (1, 1, 40);
INSERT INTO Stock (Storeid, Productid, Quantity) VALUES (1, 2, 100);
INSERT INTO Stock (Storeid, Productid, Quantity) VALUES (2, 3, 60);
INSERT INTO Stock (Storeid, Productid, Quantity) VALUES (3, 4, 15);
INSERT INTO Stock (Storeid, Productid, Quantity) VALUES (4, 5, 30);
-- SignUp
INSERT INTO Signup (Customerid, Staffid, Storeid, Dateofsignup) VALUES (
    1, 1, 1, '2026-01-10'
);
INSERT INTO Signup (Customerid, Staffid, Storeid, Dateofsignup) VALUES (
    2, 3, 3, '2026-01-25'
);
INSERT INTO Signup (Customerid, Staffid, Storeid, Dateofsignup) VALUES (
    3, 5, 5, '2026-02-14'
);
INSERT INTO Signup (Customerid, Staffid, Storeid, Dateofsignup) VALUES (
    4, 2, 2, '2026-03-03'
);
INSERT INTO Signup (Customerid, Staffid, Storeid, Dateofsignup) VALUES (
    5, 4, 4, '2026-04-18'
);
