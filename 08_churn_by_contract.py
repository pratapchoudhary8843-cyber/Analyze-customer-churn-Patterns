import pandas as pd, io

CUSTOMERS = """CustomerID,CompanyName,Plan,MRR,Region,Segment,SignupDate,TenureMonths,Status,ChurnDate,ChurnReason,LastLoginDate,DaysSinceLogin,SupportTickets,NPS,RiskScore,ContractType,Seats,CustomerAge
CUST-0001,"Williams, Dudley and Proctor",Starter,49,Asia Pacific,Enterprise,2023-01-26,21,Active,,,2024-10-23,8,1,7,29,Monthly,21,28
CUST-0002,Brown-Johnson,Starter,49,Europe,Mid-Market,2023-01-31,21,Churned,2023-10-26,Missing features,2024-10-20,11,8,4,45,Monthly,10,37
CUST-0003,"Arias, Carpenter and Atkins",Free,0,Asia Pacific,SMB,2024-08-26,2,Active,,,2024-10-03,28,2,1,92,Monthly,1,49
CUST-0004,King Ltd,Enterprise,1200,North America,Mid-Market,2023-12-11,10,Active,,,2024-10-18,13,4,10,27,Annual,222,59
CUST-0005,"Jackson, Rivers and Davis",Free,0,Latin America,Mid-Market,2024-04-15,6,Active,,,2024-10-01,30,5,7,68,Monthly,3,47
CUST-0006,Robertson-Bailey,Free,0,Latin America,Enterprise,2023-03-13,19,Churned,2023-12-01,Poor support,2024-10-16,15,6,2,53,Monthly,7,55
CUST-0007,Davis-Gomez,Starter,49,Middle East,Mid-Market,2024-01-09,9,Active,,,2024-10-19,12,2,6,37,Annual,4,27
CUST-0008,Gonzalez-Schmitt,Pro,299,Middle East,Mid-Market,2023-06-17,16,Active,,,2024-10-22,9,8,1,29,Monthly,28,47
CUST-0009,Kemp Group,Pro,299,North America,Enterprise,2023-02-27,20,Active,,,2024-10-29,2,5,1,13,Annual,60,41
CUST-0010,"Lee, Navarro and Hernandez",Pro,299,Europe,SMB,2024-02-10,8,Active,,,2024-10-10,21,3,9,38,Monthly,16,43
CUST-0011,Sims Ltd,Starter,49,North America,Enterprise,2023-09-27,13,Active,,,2024-10-17,14,8,5,45,Monthly,17,36
CUST-0012,Adkins LLC,Free,0,Europe,Mid-Market,2023-02-18,20,Active,,,2024-10-26,5,6,7,23,Monthly,3,43
CUST-0013,"Pitts, Gonzalez and Gray",Free,0,Latin America,SMB,2024-01-26,9,Active,,,2024-10-16,15,1,8,26,Monthly,1,32
CUST-0014,"Mclean, Flores and Miller",Pro,299,North America,SMB,2023-10-01,13,Active,,,2024-10-20,11,7,-2,23,Monthly,9,26
CUST-0015,Garcia-Powell,Enterprise,1200,Latin America,SMB,2023-09-27,13,Active,,,2024-10-06,25,8,7,55,Annual,43,54
CUST-0016,Nolan and Sons,Free,0,Middle East,Enterprise,2024-01-18,9,Active,,,2024-10-13,18,0,7,68,Monthly,7,62
CUST-0017,"Stone, Black and Smith",Free,0,Europe,SMB,2023-01-20,21,Churned,2024-02-25,Business closed,2024-10-02,29,7,-1,71,Monthly,1,29
CUST-0018,Porter-Jackson,Enterprise,1200,Asia Pacific,Enterprise,2024-06-29,4,Active,,,2024-10-26,5,2,2,21,Annual,374,55
CUST-0019,Carlson-Davis,Starter,49,Asia Pacific,Mid-Market,2024-09-13,1,Active,,,2024-10-24,7,6,8,56,Annual,8,54
CUST-0020,Mccormick Group,Starter,49,North America,SMB,2024-03-24,7,Active,,,2024-10-16,15,5,-2,36,Monthly,2,34
CUST-0021,Moody-Ochoa,Starter,49,North America,Enterprise,2023-08-24,14,Active,,,2024-10-30,1,5,-1,25,Annual,17,44
CUST-0022,Garcia-Brown,Starter,49,Europe,Mid-Market,2023-10-13,12,Active,,,2024-10-24,7,7,1,31,Monthly,10,44
CUST-0023,"Reyes, Tate and Johnson",Pro,299,Europe,Enterprise,2024-02-21,8,Active,,,2024-10-27,4,0,8,11,Monthly,57,63
CUST-0024,"Ryan, Gonzalez and Watson",Pro,299,North America,Enterprise,2023-04-11,18,Active,,,2024-10-07,24,3,1,44,Monthly,59,31
CUST-0025,Wells LLC,Free,0,Asia Pacific,Enterprise,2024-04-04,7,Churned,2024-06-19,Too expensive,2024-10-06,25,1,-2,68,Monthly,6,37
CUST-0026,Holloway-Wagner,Pro,299,Latin America,Mid-Market,2024-07-07,3,Active,,,2024-10-28,3,2,4,15,Monthly,25,28
CUST-0027,"Wilson, Griffin and Miller",Starter,49,Middle East,SMB,2023-08-07,15,Active,,,2024-10-02,29,7,2,72,Monthly,5,31
CUST-0028,Rodriguez-Klein,Starter,49,North America,SMB,2024-07-23,3,Active,,,2024-10-15,16,0,7,50,Monthly,5,38
CUST-0029,Jones-Perez,Pro,299,Latin America,Mid-Market,2023-03-04,20,Active,,,2024-10-29,2,0,6,19,Annual,16,34
CUST-0030,Marsh LLC,Free,0,Europe,Enterprise,2023-07-10,15,Churned,2023-09-12,Switched to competitor,2024-10-06,25,3,7,67,Monthly,8,33
CUST-0031,"Barton, Anderson and Daugherty",Starter,49,Middle East,SMB,2024-09-26,1,Active,,,2024-10-09,22,5,1,63,Annual,7,60
CUST-0032,Dean PLC,Free,0,Europe,Enterprise,2023-05-15,17,Active,,,2024-10-21,10,1,-2,32,Monthly,7,31
CUST-0033,Pearson and Sons,Starter,49,North America,SMB,2024-07-30,3,Active,,,2024-10-28,3,1,1,14,Monthly,4,63
CUST-0034,Casey-Tapia,Starter,49,Asia Pacific,Mid-Market,2023-06-11,16,Active,,,2024-10-13,18,8,-2,43,Annual,10,26
CUST-0035,Becker Inc,Pro,299,North America,Enterprise,2024-07-21,3,Active,,,2024-10-09,22,8,0,65,Monthly,57,33
CUST-0036,Rivera Group,Free,0,North America,Mid-Market,2024-09-11,1,Active,,,2024-10-20,11,4,6,67,Monthly,4,62
CUST-0037,"Graham, Woods and Moore",Starter,49,Asia Pacific,SMB,2023-02-22,20,Churned,2024-05-30,Poor support,2024-10-19,12,7,6,48,Annual,4,53
CUST-0038,"Riddle, Taylor and Riley",Pro,299,Latin America,Mid-Market,2024-07-28,3,Churned,2024-09-05,Other,2024-09-07,54,5,7,99,Annual,29,51
CUST-0039,"Becker, Cook and Lowery",Starter,49,Middle East,SMB,2024-03-16,7,Active,,,2024-10-21,10,5,1,20,Annual,2,58
CUST-0040,"Williams, Sanchez and Ward",Pro,299,Latin America,SMB,2023-04-16,18,Active,,,2024-10-13,18,2,1,53,Annual,12,59
CUST-0041,Underwood-Walls,Pro,299,Asia Pacific,SMB,2023-07-01,16,Active,,,2024-10-30,1,3,2,16,Annual,23,50
CUST-0042,Harris LLC,Free,0,Latin America,SMB,2023-04-21,18,Active,,,2024-10-29,2,7,3,39,Monthly,1,65
CUST-0043,"Bell, Walker and Nelson",Free,0,Asia Pacific,SMB,2023-08-22,14,Churned,2024-08-23,Too expensive,2024-09-30,31,8,4,74,Monthly,1,58
CUST-0044,Leach LLC,Pro,299,North America,Enterprise,2024-07-03,4,Active,,,2024-10-30,1,2,7,15,Monthly,52,63
CUST-0045,York-Singh,Enterprise,1200,North America,Mid-Market,2023-09-29,13,Active,,,2024-10-11,20,8,-1,27,Monthly,263,62
CUST-0046,Freeman-Schmidt,Starter,49,Asia Pacific,SMB,2024-08-13,2,Active,,,2024-10-29,2,8,8,30,Monthly,2,61
CUST-0047,Daniels-Walters,Pro,299,Europe,Mid-Market,2023-07-21,15,Active,,,2024-10-28,3,1,9,29,Monthly,34,42
CUST-0048,"Cisneros, Morgan and Castro",Enterprise,1200,North America,Mid-Market,2024-06-03,5,Active,,,2024-10-17,14,8,0,25,Annual,157,62
CUST-0049,Cruz-Edwards,Free,0,Europe,Mid-Market,2024-01-24,9,Active,,,2024-10-02,29,4,2,77,Monthly,3,42
CUST-0050,Castillo and Sons,Free,0,Europe,SMB,2024-08-16,2,Active,,,2024-10-20,11,3,6,57,Monthly,2,31
CUST-0051,Harrison Group,Starter,49,North America,Mid-Market,2023-06-23,16,Active,,,2024-10-21,10,3,8,19,Monthly,9,50
CUST-0052,Morris-Knight,Free,0,Europe,Mid-Market,2023-07-23,15,Churned,2023-09-14,Too expensive,2024-09-21,40,7,4,90,Monthly,4,26
CUST-0053,Salazar-West,Pro,299,North America,Mid-Market,2024-08-12,2,Active,,,2024-10-08,23,1,10,51,Monthly,35,52
CUST-0054,"Riley, Bright and Bailey",Starter,49,Europe,SMB,2023-06-30,16,Active,,,2024-10-08,23,3,-1,60,Annual,3,50
CUST-0055,"Barr, Wright and Atkinson",Starter,49,Latin America,Mid-Market,2024-04-20,6,Active,,,2024-10-13,18,8,4,31,Monthly,10,62
CUST-0056,"York, Young and Dudley",Pro,299,Asia Pacific,SMB,2024-07-15,3,Active,,,2024-10-25,6,4,10,12,Annual,7,41
CUST-0057,Watson Inc,Free,0,Europe,Mid-Market,2023-10-11,12,Active,,,2024-10-14,17,3,2,44,Monthly,4,39
CUST-0058,Torres-Randall,Free,0,North America,Mid-Market,2024-07-07,3,Active,,,2024-10-26,5,3,-1,34,Monthly,4,59
CUST-0059,Lewis Ltd,Starter,49,Europe,Mid-Market,2023-12-05,11,Active,,,2024-10-17,14,0,10,53,Monthly,10,25
CUST-0060,Marks PLC,Starter,49,Latin America,Enterprise,2024-05-03,6,Churned,2024-08-31,Too expensive,2024-09-27,34,6,6,82,Monthly,18,44
CUST-0061,Maxwell and Sons,Pro,299,Europe,SMB,2024-07-13,3,Active,,,2024-10-02,29,5,8,65,Annual,8,54
CUST-0062,"Schwartz, Gilbert and Jimenez",Pro,299,Europe,SMB,2024-02-19,8,Active,,,2024-10-04,27,8,-2,62,Annual,11,26
CUST-0063,Booker Ltd,Enterprise,1200,Latin America,SMB,2024-08-29,2,Active,,,2024-10-30,1,4,4,20,Annual,138,41
CUST-0064,"Blankenship, Mitchell and Combs",Free,0,Latin America,SMB,2024-04-10,6,Active,,,2024-10-06,25,6,2,70,Monthly,1,51
CUST-0065,Williams-Johnson,Pro,299,Middle East,SMB,2024-04-26,6,Churned,2024-10-11,Too expensive,2024-09-29,32,0,1,67,Annual,14,50
CUST-0066,Taylor Group,Free,0,North America,Mid-Market,2023-01-21,21,Active,,,2024-10-23,8,3,5,36,Monthly,3,24
CUST-0067,Simpson-Hayden,Pro,299,Asia Pacific,SMB,2024-01-13,9,Active,,,2024-10-11,20,4,-1,56,Monthly,15,25
CUST-0068,"Payne, Jones and Ferguson",Starter,49,Middle East,SMB,2023-11-16,11,Active,,,2024-10-01,30,3,-1,64,Monthly,2,45
CUST-0069,Jackson-Mann,Starter,49,Europe,SMB,2023-09-06,14,Churned,2024-03-08,Business closed,2024-09-13,48,8,4,99,Monthly,1,40
CUST-0070,Zimmerman and Sons,Pro,299,North America,SMB,2023-03-12,19,Active,,,2024-10-20,11,7,-1,13,Monthly,12,26
CUST-0071,English-Davis,Starter,49,North America,Mid-Market,2024-01-06,9,Active,,,2024-10-04,27,4,7,58,Monthly,4,63
CUST-0072,Moore-Rogers,Pro,299,Europe,Mid-Market,2024-07-05,3,Active,,,2024-10-16,15,4,3,40,Annual,33,27
CUST-0073,"Huber, Gray and Austin",Pro,299,Europe,SMB,2023-03-30,19,Active,,,2024-10-16,15,0,5,34,Annual,20,61
CUST-0074,Winters-Pittman,Pro,299,Asia Pacific,SMB,2023-07-06,16,Active,,,2024-10-19,12,4,6,37,Monthly,13,60
CUST-0075,Holland-Ayers,Free,0,Asia Pacific,SMB,2023-07-15,15,Churned,2024-08-16,Missing features,2024-09-16,45,0,-1,99,Monthly,1,54
CUST-0076,Miller-Brown,Free,0,Asia Pacific,SMB,2024-02-19,8,Active,,,2024-10-21,10,8,6,26,Monthly,1,46
CUST-0077,Foster-Moss,Free,0,North America,Mid-Market,2024-07-17,3,Active,,,2024-10-08,23,5,-1,59,Monthly,3,51
CUST-0078,"Bell, Wood and Wilkins",Pro,299,Europe,Mid-Market,2023-07-09,16,Active,,,2024-10-07,24,8,7,52,Annual,10,59
CUST-0079,Ramirez-Wood,Free,0,North America,Mid-Market,2023-04-13,18,Active,,,2024-10-21,10,4,-2,37,Monthly,4,57
CUST-0080,Morgan-Russo,Enterprise,1200,Asia Pacific,Mid-Market,2024-07-20,3,Active,,,2024-10-26,5,1,-2,22,Annual,255,24
CUST-0081,Scott LLC,Starter,49,Middle East,SMB,2024-04-25,6,Active,,,2024-10-20,11,1,4,36,Monthly,3,50
CUST-0082,Gross LLC,Starter,49,North America,Mid-Market,2024-08-13,2,Active,,,2024-10-29,2,4,-1,27,Monthly,7,58
CUST-0083,"Jones, Williamson and Johnson",Enterprise,1200,North America,Mid-Market,2023-05-02,18,Active,,,2024-10-17,14,7,5,16,Annual,226,63
CUST-0084,Henry-Adams,Free,0,Europe,SMB,2024-08-25,2,Active,,,2024-10-21,10,1,10,37,Monthly,2,34
CUST-0085,Townsend-Clark,Free,0,Europe,Mid-Market,2023-08-05,15,Churned,2023-10-15,Too expensive,2024-10-10,21,7,2,52,Monthly,4,42
CUST-0086,Mcmahon-Morgan,Free,0,Latin America,SMB,2023-10-23,12,Active,,,2024-10-08,23,3,2,59,Monthly,2,60
CUST-0087,Keller-Ferguson,Pro,299,North America,SMB,2024-08-26,2,Active,,,2024-10-01,30,4,0,71,Annual,8,52
CUST-0088,Bright-Newman,Free,0,Asia Pacific,Mid-Market,2023-06-19,16,Active,,,2024-10-11,20,4,5,58,Monthly,3,54
CUST-0089,Collins LLC,Free,0,North America,SMB,2023-11-08,11,Active,,,2024-10-22,9,6,9,26,Monthly,2,31
CUST-0090,Clark PLC,Free,0,Europe,SMB,2023-09-14,13,Churned,2024-02-08,Other,2024-09-15,46,4,7,99,Monthly,3,25
CUST-0091,"Thompson, Hall and Bender",Free,0,Middle East,SMB,2023-06-29,16,Active,,,2024-10-10,21,7,-1,51,Monthly,1,50
CUST-0092,"Miller, Tran and Rodriguez",Starter,49,North America,SMB,2024-02-23,8,Active,,,2024-10-09,22,6,9,56,Monthly,2,28
CUST-0093,"Davis, Johnson and Joseph",Starter,49,North America,SMB,2024-02-15,8,Active,,,2024-10-13,18,6,6,50,Annual,2,43
CUST-0094,Rodriguez-Morton,Pro,299,Europe,SMB,2023-01-02,22,Active,,,2024-10-13,18,8,3,40,Annual,1,27
CUST-0095,Perkins Inc,Starter,49,North America,SMB,2024-05-25,5,Active,,,2024-10-06,25,7,-1,66,Monthly,5,54
CUST-0096,"Bowers, Lindsey and Davis",Free,0,North America,Mid-Market,2024-09-15,1,Active,,,2024-10-08,23,8,4,81,Monthly,3,63
CUST-0097,Chavez Inc,Free,0,Middle East,SMB,2023-04-27,18,Active,,,2024-10-27,4,4,4,23,Monthly,1,33
CUST-0098,Stone and Sons,Pro,299,North America,SMB,2024-04-28,6,Active,,,2024-10-13,18,8,9,38,Annual,1,24
CUST-0099,Fritz-Ross,Pro,299,Asia Pacific,SMB,2023-03-13,19,Active,,,2024-10-05,26,0,2,58,Annual,5,37
CUST-0100,"Vance, Hoffman and Taylor",Pro,299,Europe,SMB,2024-08-24,2,Active,,,2024-10-09,22,8,5,49,Annual,18,50
CUST-0101,Rocha-Gaines,Free,0,North America,Mid-Market,2024-07-19,3,Active,,,2024-10-18,13,6,1,41,Monthly,3,50
CUST-0102,"Flores, Price and Coleman",Pro,299,Europe,Enterprise,2024-02-25,8,Active,,,2024-10-07,24,6,4,53,Annual,43,55
CUST-0103,Torres-Peterson,Enterprise,1200,North America,SMB,2023-06-05,17,Active,,,2024-10-29,2,7,-1,20,Annual,118,55
CUST-0104,"Stevens, Cooper and Harris",Starter,49,Middle East,SMB,2024-04-12,6,Churned,2024-06-17,Missing features,2024-09-10,51,4,3,99,Monthly,3,61
CUST-0105,Martinez LLC,Starter,49,Europe,Enterprise,2024-02-12,8,Active,,,2024-10-03,28,7,6,59,Monthly,19,32
CUST-0106,Austin and Sons,Free,0,North America,Enterprise,2023-03-12,19,Churned,2024-01-30,Other,2024-09-04,57,1,5,99,Monthly,8,45
CUST-0107,Cooper PLC,Free,0,Europe,SMB,2023-11-03,12,Active,,,2024-10-29,2,3,6,22,Monthly,1,45
CUST-0108,Kelley-Gutierrez,Starter,49,Europe,SMB,2023-07-04,16,Active,,,2024-10-28,3,3,5,21,Monthly,1,40
CUST-0109,Brady-Castro,Enterprise,1200,North America,Mid-Market,2023-05-27,17,Active,,,2024-10-10,21,4,8,40,Annual,207,46
CUST-0110,Washington-Rogers,Starter,49,Middle East,SMB,2023-03-17,19,Active,,,2024-10-19,12,6,9,40,Annual,5,48
CUST-0111,"Garcia, Hebert and Mathis",Free,0,Europe,Enterprise,2023-11-06,12,Churned,2024-06-19,Business closed,2024-10-15,16,4,-2,49,Monthly,7,43
CUST-0112,Thomas and Sons,Enterprise,1200,Latin America,Mid-Market,2024-02-10,8,Active,,,2024-10-12,19,0,7,48,Annual,126,65
CUST-0113,Bell LLC,Pro,299,Asia Pacific,Mid-Market,2023-10-21,12,Active,,,2024-10-23,8,2,8,16,Annual,36,60
CUST-0114,Frost Group,Free,0,North America,SMB,2023-02-10,20,Active,,,2024-10-16,15,2,-1,41,Monthly,1,25
CUST-0115,Navarro-Johnson,Enterprise,1200,Latin America,SMB,2023-12-01,11,Active,,,2024-10-25,6,8,2,18,Annual,82,62
CUST-0116,"West, Mullen and Chan",Pro,299,Middle East,SMB,2023-09-21,13,Active,,,2024-10-15,16,5,10,49,Annual,14,63
CUST-0117,Bryant-Stone,Free,0,Latin America,Mid-Market,2023-03-19,19,Churned,2023-12-05,Business closed,2024-09-05,56,1,10,99,Monthly,4,43
CUST-0118,Robinson and Sons,Starter,49,Europe,Mid-Market,2023-09-28,13,Active,,,2024-10-16,15,4,7,33,Monthly,9,26
CUST-0119,Ruiz LLC,Starter,49,Middle East,SMB,2024-01-16,9,Active,,,2024-10-23,8,3,8,17,Monthly,3,43
CUST-0120,Malone-Short,Free,0,Asia Pacific,SMB,2024-04-20,6,Active,,,2024-10-21,10,0,-2,41,Monthly,2,28
CUST-0121,Sanders-Anderson,Free,0,Europe,Mid-Market,2024-05-19,5,Active,,,2024-10-23,8,8,4,39,Monthly,5,57
CUST-0122,Ortiz and Sons,Starter,49,North America,SMB,2023-06-08,17,Active,,,2024-10-10,21,6,2,48,Monthly,7,65
CUST-0123,Williams Ltd,Free,0,North America,Mid-Market,2024-01-15,9,Active,,,2024-10-16,15,8,8,62,Monthly,4,46
CUST-0124,Mccarthy Group,Starter,49,Middle East,Mid-Market,2024-02-12,8,Active,,,2024-10-27,4,1,8,16,Monthly,6,40
CUST-0125,Conner-Bishop,Free,0,North America,Mid-Market,2024-09-03,1,Active,,,2024-10-29,2,1,10,42,Monthly,6,38
CUST-0126,Lopez-Cooper,Starter,49,North America,Mid-Market,2024-08-23,2,Active,,,2024-10-03,28,0,2,66,Monthly,6,64
CUST-0127,Daniel Group,Pro,299,Asia Pacific,SMB,2023-05-29,17,Active,,,2024-10-13,18,0,3,39,Monthly,11,60
CUST-0128,"Rodriguez, Elliott and Brown",Pro,299,North America,SMB,2023-09-01,14,Active,,,2024-10-30,1,6,6,14,Annual,8,31
CUST-0129,Butler Ltd,Free,0,Europe,SMB,2023-03-07,20,Active,,,2024-10-06,25,0,9,57,Monthly,3,43
CUST-0130,Galloway PLC,Pro,299,Middle East,SMB,2024-06-17,4,Active,,,2024-10-10,21,7,4,56,Annual,17,27
CUST-0131,"Davis, Austin and White",Starter,49,North America,SMB,2023-04-21,18,Active,,,2024-10-01,30,2,2,51,Monthly,1,59
CUST-0132,Mccullough and Sons,Starter,49,Europe,Mid-Market,2024-08-22,2,Active,,,2024-10-20,11,4,5,47,Monthly,9,64
CUST-0133,Mitchell and Sons,Starter,49,Latin America,Mid-Market,2024-03-16,7,Active,,,2024-10-08,23,3,4,65,Annual,10,31
CUST-0134,"Newton, Pena and Gibson",Starter,49,Europe,SMB,2023-08-22,14,Active,,,2024-10-04,27,1,3,69,Annual,3,44
CUST-0135,Simmons-Garner,Starter,49,North America,SMB,2023-09-19,13,Active,,,2024-10-26,5,6,-1,19,Monthly,1,41
CUST-0136,Harrison-Foster,Pro,299,North America,Enterprise,2024-01-17,9,Active,,,2024-10-13,18,8,3,32,Annual,50,63
CUST-0137,Stanley-Johnson,Pro,299,Latin America,SMB,2024-02-25,8,Active,,,2024-10-09,22,4,7,55,Monthly,10,64
CUST-0138,George Group,Free,0,North America,SMB,2023-04-17,18,Active,,,2024-10-24,7,1,3,28,Monthly,2,47
CUST-0139,"Stephens, Stewart and Gibson",Pro,299,Latin America,Enterprise,2024-01-12,9,Active,,,2024-10-22,9,8,-2,11,Annual,52,30
CUST-0140,Gibson-Brown,Starter,49,Latin America,SMB,2023-10-01,13,Churned,2024-03-18,Switched to competitor,2024-10-02,29,2,0,59,Monthly,6,60
CUST-0141,"Pineda, Kim and Buckley",Starter,49,Europe,SMB,2024-02-15,8,Churned,2024-09-21,Switched to competitor,2024-10-20,11,2,3,42,Monthly,2,27
CUST-0142,Hodges LLC,Free,0,Europe,Enterprise,2023-11-29,11,Active,,,2024-10-12,19,2,0,59,Monthly,6,41
CUST-0143,Greer-Hess,Pro,299,Europe,SMB,2023-02-20,20,Active,,,2024-10-22,9,3,10,15,Monthly,8,57
CUST-0144,"Ramirez, Wells and Beck",Starter,49,Asia Pacific,Mid-Market,2023-12-20,10,Active,,,2024-10-21,10,8,8,34,Annual,12,46
CUST-0145,Smith PLC,Free,0,Middle East,Mid-Market,2023-08-14,14,Active,,,2024-10-11,20,4,2,60,Monthly,3,63
CUST-0146,Brady Ltd,Free,0,North America,SMB,2023-01-08,22,Active,,,2024-10-17,14,3,6,45,Monthly,3,43
CUST-0147,"Nelson, Evans and Banks",Starter,49,Europe,Mid-Market,2023-12-29,10,Churned,2024-02-18,Missing features,2024-09-22,39,6,2,98,Monthly,10,30
CUST-0148,"Smith, Durham and Dunn",Free,0,Asia Pacific,Mid-Market,2023-01-22,21,Active,,,2024-10-25,6,5,-1,22,Monthly,3,64
CUST-0149,"Hicks, Rodriguez and Taylor",Starter,49,Latin America,Mid-Market,2023-04-19,18,Active,,,2024-10-12,19,3,3,44,Monthly,7,65
CUST-0150,Peck LLC,Pro,299,Europe,SMB,2023-03-20,19,Active,,,2024-10-27,4,5,3,16,Monthly,15,55
CUST-0151,"Stone, Roberson and Smith",Pro,299,North America,Mid-Market,2023-06-01,17,Active,,,2024-10-26,5,1,0,15,Annual,19,27
CUST-0152,Franco LLC,Enterprise,1200,Asia Pacific,SMB,2024-05-20,5,Active,,,2024-10-12,19,5,8,44,Annual,253,63
CUST-0153,Davidson and Sons,Free,0,Europe,SMB,2024-03-26,7,Churned,2024-08-16,Switched to competitor,2024-09-01,60,7,-2,99,Monthly,1,64
CUST-0154,Hinton-Carter,Free,0,Europe,Mid-Market,2023-10-21,12,Churned,2024-01-05,Switched to competitor,2024-09-19,42,0,5,97,Monthly,4,49
CUST-0155,Kelly-Ruiz,Enterprise,1200,Middle East,SMB,2024-08-08,2,Active,,,2024-10-20,11,5,9,23,Monthly,197,54
CUST-0156,Chase-Davis,Free,0,Europe,Mid-Market,2023-06-26,16,Churned,2024-07-22,Missing features,2024-09-23,38,5,3,81,Monthly,3,45
CUST-0157,Cooper-Bishop,Enterprise,1200,Asia Pacific,SMB,2024-02-01,9,Active,,,2024-10-20,11,5,-1,22,Annual,46,23
CUST-0158,Bean PLC,Starter,49,Latin America,Enterprise,2024-01-31,9,Active,,,2024-10-07,24,2,3,55,Monthly,17,45
CUST-0159,Wagner Inc,Free,0,Europe,Mid-Market,2023-05-25,17,Active,,,2024-10-21,10,1,2,49,Monthly,4,41
CUST-0160,"Le, Martin and Vasquez",Starter,49,Asia Pacific,Enterprise,2023-12-03,11,Active,,,2024-10-09,22,8,-1,50,Monthly,20,33
CUST-0161,Stanley Ltd,Starter,49,North America,Enterprise,2024-03-09,7,Active,,,2024-10-30,1,7,1,13,Monthly,18,35
CUST-0162,Wells-Davis,Free,0,Europe,Mid-Market,2023-05-21,17,Churned,2023-11-18,Poor support,2024-10-15,16,8,-2,51,Monthly,3,43
CUST-0163,"Johnson, Ramirez and Cook",Pro,299,Asia Pacific,Mid-Market,2024-09-24,1,Active,,,2024-10-18,13,2,9,52,Monthly,28,53
CUST-0164,Farrell and Sons,Starter,49,North America,SMB,2024-02-25,8,Active,,,2024-10-07,24,4,10,61,Annual,2,34
CUST-0165,Duarte Group,Pro,299,Europe,Mid-Market,2024-04-04,7,Active,,,2024-10-23,8,5,8,17,Annual,11,36
CUST-0166,"Scott, Spears and Rodriguez",Enterprise,1200,Asia Pacific,Mid-Market,2024-03-27,7,Active,,,2024-10-21,10,6,0,35,Monthly,171,30
CUST-0167,Logan-King,Pro,299,Europe,Enterprise,2024-09-11,1,Active,,,2024-10-22,9,8,-1,50,Monthly,45,31
CUST-0168,Woods Group,Free,0,Europe,Mid-Market,2023-06-14,16,Active,,,2024-10-02,29,1,1,74,Monthly,4,26
CUST-0169,"Green, Pratt and Liu",Pro,299,North America,Enterprise,2023-12-24,10,Active,,,2024-10-17,14,5,1,42,Monthly,70,40
CUST-0170,Payne-Peterson,Free,0,North America,SMB,2023-04-12,18,Active,,,2024-10-10,21,0,2,60,Monthly,3,28
CUST-0171,"Powell, White and Foley",Enterprise,1200,Europe,Enterprise,2024-04-28,6,Active,,,2024-10-26,5,0,2,14,Annual,394,54
CUST-0172,Newton LLC,Free,0,Europe,SMB,2023-06-03,17,Active,,,2024-10-07,24,4,1,53,Monthly,1,56
CUST-0173,Barnes-Jones,Free,0,Europe,SMB,2023-02-18,20,Churned,2024-06-30,Too expensive,2024-09-20,41,2,2,91,Monthly,2,55
CUST-0174,"Elliott, Moore and Montgomery",Starter,49,Europe,Mid-Market,2024-09-21,1,Active,,,2024-10-12,19,1,6,65,Annual,11,24
CUST-0175,"Valencia, Anderson and Chavez",Enterprise,1200,Europe,SMB,2023-03-11,20,Active,,,2024-10-13,18,7,-2,11,Annual,81,64
CUST-0176,Schneider-Kramer,Starter,49,Europe,SMB,2024-01-18,9,Active,,,2024-10-30,1,3,9,14,Monthly,4,43
CUST-0177,"Jensen, Davis and Richardson",Pro,299,Europe,SMB,2023-04-17,18,Active,,,2024-10-07,24,2,10,50,Monthly,30,61
CUST-0178,Mayo-Harrison,Pro,299,North America,Mid-Market,2024-05-05,5,Active,,,2024-10-05,26,7,-2,52,Annual,27,30
CUST-0179,"Meyer, Fields and Gonzales",Free,0,Europe,Enterprise,2023-02-14,20,Active,,,2024-10-02,29,8,5,89,Monthly,7,60
CUST-0180,Castillo LLC,Free,0,Asia Pacific,Enterprise,2023-07-15,15,Active,,,2024-10-03,28,5,2,74,Monthly,8,46
CUST-0181,"Johns, Jefferson and Vazquez",Free,0,Europe,Enterprise,2024-01-12,9,Active,,,2024-10-18,13,7,9,42,Monthly,8,31
CUST-0182,"Valencia, Richardson and Stephenson",Starter,49,Asia Pacific,SMB,2024-06-15,4,Active,,,2024-10-28,3,2,6,5,Monthly,2,32
CUST-0183,Preston Inc,Free,0,Europe,SMB,2023-04-16,18,Churned,2024-03-13,Missing features,2024-09-13,48,5,7,99,Monthly,1,33
CUST-0184,Anderson LLC,Enterprise,1200,Middle East,SMB,2023-10-09,12,Active,,,2024-10-05,26,6,3,45,Monthly,35,61
CUST-0185,"Myers, Martin and Garrett",Starter,49,Europe,SMB,2023-06-13,16,Active,,,2024-10-26,5,3,10,29,Monthly,3,32
CUST-0186,Colon and Sons,Starter,49,North America,SMB,2024-01-06,9,Active,,,2024-10-12,19,7,3,38,Monthly,8,50
CUST-0187,"Hall, Gilmore and Craig",Starter,49,North America,Enterprise,2023-03-20,19,Active,,,2024-10-14,17,0,9,38,Annual,19,24
CUST-0188,Davis Group,Free,0,North America,Mid-Market,2024-06-14,4,Active,,,2024-10-13,18,7,1,60,Monthly,3,48
CUST-0189,"Bautista, Glass and Ellis",Enterprise,1200,North America,SMB,2023-10-20,12,Active,,,2024-10-15,16,7,-1,33,Monthly,49,45
CUST-0190,"Rogers, Garcia and Leblanc",Pro,299,North America,Mid-Market,2023-11-24,11,Active,,,2024-10-08,23,4,0,53,Annual,25,65
CUST-0191,"Dixon, Clark and Burch",Pro,299,Asia Pacific,SMB,2023-06-28,16,Active,,,2024-10-14,17,7,-2,41,Annual,21,37
CUST-0192,Miller-Chavez,Starter,49,Middle East,SMB,2024-08-09,2,Active,,,2024-10-05,26,1,-1,91,Monthly,3,50
CUST-0193,Garrett Inc,Free,0,North America,SMB,2024-05-05,5,Active,,,2024-10-06,25,1,5,58,Monthly,2,61
CUST-0194,Ward and Sons,Starter,49,Latin America,Mid-Market,2024-06-13,4,Active,,,2024-10-02,29,2,10,74,Annual,5,40
CUST-0195,Rogers-Long,Enterprise,1200,North America,SMB,2024-03-19,7,Active,,,2024-10-03,28,5,9,58,Annual,89,50
CUST-0196,"Gallagher, Romero and Lawrence",Free,0,North America,SMB,2024-06-15,4,Active,,,2024-10-03,28,8,2,74,Monthly,3,36
CUST-0197,Evans PLC,Free,0,Middle East,SMB,2023-11-07,11,Active,,,2024-10-28,3,5,7,20,Monthly,1,56
CUST-0198,Nguyen-Smith,Free,0,Asia Pacific,SMB,2023-01-30,21,Churned,2024-10-11,Too expensive,2024-10-08,23,0,5,60,Monthly,2,37
CUST-0199,Whitehead Group,Pro,299,Asia Pacific,SMB,2024-07-12,3,Active,,,2024-10-21,10,1,9,16,Annual,1,41
CUST-0200,Pena-Johnson,Free,0,North America,Mid-Market,2024-03-26,7,Active,,,2024-10-16,15,5,9,49,Monthly,3,52
CUST-0201,Mclaughlin-Hernandez,Free,0,North America,SMB,2023-12-20,10,Active,,,2024-10-26,5,1,2,29,Monthly,1,34
CUST-0202,Harvey-Gomez,Starter,49,Europe,Enterprise,2023-05-25,17,Churned,2023-11-19,Other,2024-09-12,49,2,3,91,Annual,19,45
CUST-0203,Williams and Sons,Enterprise,1200,Europe,SMB,2023-11-17,11,Active,,,2024-10-25,6,0,-1,5,Annual,1,65
CUST-0204,Williams-Weeks,Enterprise,1200,North America,SMB,2024-06-01,5,Active,,,2024-10-23,8,0,2,20,Monthly,1,58
CUST-0205,Jones-Moore,Starter,49,Latin America,Mid-Market,2024-04-26,6,Active,,,2024-10-30,1,6,3,22,Monthly,7,50
CUST-0206,Hernandez-Castillo,Free,0,Europe,SMB,2023-02-22,20,Active,,,2024-10-24,7,6,6,24,Monthly,2,51
CUST-0207,Rodriguez LLC,Starter,49,Middle East,SMB,2024-07-17,3,Active,,,2024-10-11,20,5,6,52,Monthly,2,40
CUST-0208,"Turner, Hernandez and West",Enterprise,1200,Europe,SMB,2023-05-28,17,Active,,,2024-10-14,17,0,0,29,Monthly,93,46
CUST-0209,Velasquez LLC,Pro,299,North America,Mid-Market,2024-04-30,6,Active,,,2024-10-26,5,2,4,10,Monthly,19,54
CUST-0210,Hall Group,Enterprise,1200,Latin America,Mid-Market,2023-11-03,12,Active,,,2024-10-14,17,4,5,27,Annual,190,55
CUST-0211,Harris PLC,Pro,299,Asia Pacific,Mid-Market,2024-01-13,9,Active,,,2024-10-27,4,0,7,25,Monthly,21,48
CUST-0212,Rodriguez-Blanchard,Starter,49,North America,SMB,2024-08-15,2,Active,,,2024-10-07,24,8,8,63,Annual,5,32
CUST-0213,Harris-Young,Pro,299,Asia Pacific,SMB,2024-01-25,9,Active,,,2024-10-09,22,7,3,48,Annual,18,34
CUST-0214,Wood-Neal,Starter,49,Europe,Mid-Market,2024-02-27,8,Active,,,2024-10-17,14,7,9,50,Monthly,12,60
CUST-0215,Huff LLC,Pro,299,Europe,SMB,2023-05-22,17,Active,,,2024-10-13,18,2,5,34,Annual,9,30
CUST-0216,Conrad and Sons,Enterprise,1200,Asia Pacific,Mid-Market,2023-12-17,10,Active,,,2024-10-09,22,4,7,53,Annual,195,38
CUST-0217,Jones-Holmes,Starter,49,North America,SMB,2023-09-10,13,Active,,,2024-10-21,10,3,9,34,Monthly,4,25
CUST-0218,"Young, Jones and Daugherty",Pro,299,Middle East,Mid-Market,2023-11-21,11,Active,,,2024-10-13,18,4,2,61,Annual,25,63
CUST-0219,Smith Ltd,Free,0,Asia Pacific,SMB,2024-07-10,3,Active,,,2024-10-18,13,4,9,56,Monthly,1,52
CUST-0220,"Henry, Martinez and Gomez",Free,0,Europe,SMB,2024-03-28,7,Active,,,2024-10-07,24,8,2,45,Monthly,1,45
CUST-0221,Hamilton PLC,Enterprise,1200,North America,Enterprise,2023-10-06,13,Active,,,2024-10-11,20,3,8,38,Annual,452,57
CUST-0222,Delgado Group,Free,0,Europe,Mid-Market,2023-04-13,18,Active,,,2024-10-08,23,2,-2,54,Monthly,3,28
CUST-0223,Allen Inc,Enterprise,1200,Asia Pacific,Mid-Market,2023-06-11,16,Active,,,2024-10-01,30,4,3,63,Annual,155,55
CUST-0224,Petty-Rojas,Free,0,Asia Pacific,SMB,2023-03-02,20,Active,,,2024-10-28,3,0,0,18,Monthly,1,29
CUST-0225,Webb Group,Starter,49,Europe,Enterprise,2023-06-30,16,Active,,,2024-10-29,2,4,-2,24,Monthly,20,40
CUST-0226,"Evans, Odonnell and George",Free,0,Middle East,SMB,2024-08-04,2,Active,,,2024-10-01,30,8,6,81,Monthly,1,27
CUST-0227,"Thomas, Campos and Kelly",Starter,49,North America,Mid-Market,2023-05-18,17,Active,,,2024-10-16,15,4,9,38,Monthly,11,32
CUST-0228,Yang Inc,Free,0,Asia Pacific,SMB,2023-12-12,10,Active,,,2024-10-12,19,6,4,68,Monthly,2,39
CUST-0229,Wright LLC,Starter,49,North America,SMB,2023-03-30,19,Active,,,2024-10-27,4,4,4,22,Monthly,1,50
CUST-0230,Wong LLC,Free,0,Europe,Mid-Market,2023-10-01,13,Active,,,2024-10-21,10,4,8,41,Monthly,3,54
CUST-0231,Mcpherson-Cole,Starter,49,Latin America,Mid-Market,2023-08-30,14,Churned,2023-11-28,Missing features,2024-10-11,20,4,9,41,Monthly,10,31
CUST-0232,"Jackson, Gonzalez and Williams",Free,0,North America,SMB,2023-10-30,12,Active,,,2024-10-23,8,2,5,39,Monthly,1,49
CUST-0233,Thompson Inc,Pro,299,Europe,Mid-Market,2024-09-12,1,Active,,,2024-10-08,23,3,10,58,Annual,20,27
CUST-0234,"Carter, Arnold and Davis",Free,0,Europe,Mid-Market,2024-09-02,1,Active,,,2024-10-28,3,5,-1,40,Monthly,3,36
CUST-0235,Ortiz-Hendricks,Enterprise,1200,Europe,SMB,2023-04-25,18,Active,,,2024-10-13,18,8,5,39,Annual,96,50
CUST-0236,"Cruz, Zimmerman and Lloyd",Free,0,North America,Mid-Market,2023-07-30,15,Active,,,2024-10-15,16,0,5,45,Monthly,3,44
CUST-0237,Wells-Williams,Free,0,North America,SMB,2024-03-01,8,Active,,,2024-10-29,2,4,-2,12,Monthly,1,23
CUST-0238,Mason-Clark,Pro,299,North America,SMB,2024-08-15,2,Active,,,2024-10-17,14,0,-1,36,Monthly,10,48
CUST-0239,"Garcia, Murphy and Campos",Enterprise,1200,Asia Pacific,Mid-Market,2024-04-28,6,Active,,,2024-10-17,14,6,3,31,Annual,55,25
CUST-0240,Williams LLC,Enterprise,1200,Latin America,SMB,2024-01-27,9,Active,,,2024-10-01,30,8,0,61,Annual,138,47
CUST-0241,"Decker, Bradford and Mcmahon",Pro,299,Middle East,Mid-Market,2023-12-23,10,Active,,,2024-10-13,18,0,2,37,Annual,22,54
CUST-0242,"Bradshaw, Fields and Hayes",Starter,49,Latin America,SMB,2024-07-11,3,Active,,,2024-10-18,13,5,0,44,Monthly,7,45
CUST-0243,"Liu, Alexander and Hill",Free,0,Europe,SMB,2023-04-26,18,Churned,2024-07-28,Switched to competitor,2024-10-20,11,0,1,39,Monthly,1,37
CUST-0244,Mendoza-Barrett,Pro,299,North America,Enterprise,2024-02-16,8,Active,,,2024-10-13,18,0,0,43,Annual,44,46
CUST-0245,"Liu, Johnson and Lambert",Starter,49,Europe,Mid-Market,2023-10-24,12,Active,,,2024-10-01,30,5,1,66,Monthly,11,27
CUST-0246,Cowan and Sons,Free,0,North America,SMB,2023-05-27,17,Active,,,2024-10-14,17,0,6,42,Monthly,1,45
CUST-0247,"Griffin, Jenkins and James",Enterprise,1200,North America,Mid-Market,2023-06-29,16,Active,,,2024-10-17,14,6,10,25,Annual,175,36
CUST-0248,Warner Inc,Starter,49,Europe,Mid-Market,2024-03-02,8,Active,,,2024-10-21,10,7,1,31,Monthly,10,23
CUST-0249,Brown PLC,Pro,299,Europe,Enterprise,2023-11-04,12,Active,,,2024-10-26,5,8,6,22,Annual,53,42
CUST-0250,Smith-Combs,Free,0,Latin America,SMB,2023-09-06,14,Churned,2024-03-23,Switched to competitor,2024-09-23,38,3,-2,71,Monthly,1,28
CUST-0251,Carroll-Moody,Free,0,Europe,Mid-Market,2024-09-11,1,Active,,,2024-10-03,28,3,5,99,Monthly,4,63
CUST-0252,"Fry, Nelson and Davis",Free,0,North America,Enterprise,2023-12-07,10,Active,,,2024-10-01,30,1,9,80,Monthly,7,43
CUST-0253,"Williams, Lopez and Ewing",Enterprise,1200,Latin America,Mid-Market,2024-05-05,5,Active,,,2024-10-08,23,4,4,42,Monthly,294,31
CUST-0254,Hart-Sloan,Starter,49,Europe,SMB,2024-01-03,10,Active,,,2024-10-19,12,1,10,32,Monthly,5,30
CUST-0255,Salinas-Palmer,Enterprise,1200,Europe,Mid-Market,2024-04-25,6,Active,,,2024-10-20,11,3,9,31,Annual,402,24
CUST-0256,Turner-Larson,Free,0,Europe,SMB,2023-09-25,13,Active,,,2024-10-12,19,2,1,49,Monthly,1,40
CUST-0257,Schroeder-Krueger,Free,0,Asia Pacific,SMB,2024-01-24,9,Active,,,2024-10-23,8,7,9,22,Monthly,1,52
CUST-0258,Mitchell-Eaton,Starter,49,Asia Pacific,SMB,2024-05-17,5,Active,,,2024-10-07,24,8,5,59,Monthly,2,30
CUST-0259,Young-Anderson,Free,0,North America,Mid-Market,2024-07-09,3,Active,,,2024-10-29,2,0,10,13,Monthly,4,52
CUST-0260,Fisher-Anthony,Free,0,North America,SMB,2023-05-21,17,Active,,,2024-10-23,8,3,6,31,Monthly,2,50
CUST-0261,Henderson Inc,Starter,49,Asia Pacific,SMB,2023-03-03,20,Active,,,2024-10-09,22,8,6,68,Annual,6,61
CUST-0262,Martinez-Rice,Starter,49,Europe,SMB,2023-01-18,21,Active,,,2024-10-22,9,8,9,22,Annual,2,22
CUST-0263,Simmons-Avery,Pro,299,Europe,SMB,2023-07-03,16,Active,,,2024-10-27,4,5,2,8,Monthly,8,27
CUST-0264,Morris-Hahn,Pro,299,Europe,SMB,2023-03-22,19,Active,,,2024-10-18,13,3,2,29,Monthly,1,23
CUST-0265,"Castillo, Moreno and Fisher",Pro,299,Europe,SMB,2023-03-24,19,Active,,,2024-10-03,28,7,-2,56,Annual,26,38
CUST-0266,Mitchell Group,Starter,49,North America,Enterprise,2023-06-25,16,Churned,2024-09-29,Missing features,2024-09-01,60,1,6,99,Annual,19,35
CUST-0267,"Williams, West and Robinson",Enterprise,1200,North America,Enterprise,2023-08-24,14,Active,,,2024-10-03,28,4,6,49,Annual,413,31
CUST-0268,"Wood, Barnett and Simmons",Starter,49,North America,Enterprise,2023-02-03,21,Active,,,2024-10-03,28,2,10,53,Annual,20,57
CUST-0269,Brown-Green,Pro,299,Latin America,SMB,2024-02-12,8,Active,,,2024-10-21,10,8,3,29,Annual,19,60
CUST-0270,Davis PLC,Starter,49,Asia Pacific,Mid-Market,2023-05-24,17,Active,,,2024-10-08,23,5,-2,59,Monthly,11,55
CUST-0271,Hawkins-Ellis,Free,0,Europe,Enterprise,2023-08-26,14,Active,,,2024-10-20,11,5,-2,30,Monthly,6,49
CUST-0272,Daniels PLC,Starter,49,Europe,SMB,2024-04-06,6,Active,,,2024-10-19,12,2,8,30,Monthly,2,29
CUST-0273,Norris LLC,Starter,49,North America,Mid-Market,2024-01-25,9,Churned,2024-07-31,Too expensive,2024-10-06,25,2,9,58,Monthly,9,40
CUST-0274,James Inc,Starter,49,Europe,SMB,2024-01-05,10,Churned,2024-02-06,Other,2024-09-23,38,2,-1,79,Annual,5,37
CUST-0275,Wright-Kim,Free,0,Europe,SMB,2024-04-04,7,Active,,,2024-10-14,17,5,4,49,Monthly,2,41
CUST-0276,"Romero, Dixon and Owens",Free,0,Asia Pacific,Mid-Market,2024-02-28,8,Active,,,2024-10-28,3,3,7,26,Monthly,3,29
CUST-0277,Hunter-Trujillo,Starter,49,North America,SMB,2024-01-25,9,Active,,,2024-10-22,9,6,2,27,Monthly,4,25
CUST-0278,"Camacho, Friedman and Riley",Starter,49,Asia Pacific,SMB,2023-03-20,19,Active,,,2024-10-23,8,3,5,36,Monthly,9,37
CUST-0279,Harrison-Jones,Free,0,Europe,SMB,2023-11-08,11,Churned,2024-06-27,Missing features,2024-09-12,49,2,2,96,Monthly,2,48
CUST-0280,Wilson and Sons,Free,0,Middle East,Enterprise,2023-07-25,15,Active,,,2024-10-25,6,4,9,41,Monthly,8,62
CUST-0281,Stevens Group,Pro,299,Latin America,SMB,2024-05-17,5,Active,,,2024-10-05,26,1,7,57,Annual,13,61
CUST-0282,Avery LLC,Free,0,Europe,Enterprise,2024-07-12,3,Active,,,2024-10-06,25,7,9,77,Monthly,8,51
CUST-0283,Williamson PLC,Free,0,Europe,SMB,2023-10-26,12,Active,,,2024-10-28,3,4,1,31,Monthly,3,26
CUST-0284,"Beard, Jones and West",Free,0,Europe,SMB,2023-06-07,17,Active,,,2024-10-05,26,7,7,53,Monthly,2,29
CUST-0285,Wiggins-Harrison,Starter,49,Asia Pacific,SMB,2024-06-02,5,Active,,,2024-10-03,28,8,7,62,Monthly,7,53
CUST-0286,Conrad-Howe,Starter,49,North America,Mid-Market,2023-03-29,19,Churned,2024-01-07,Switched to competitor,2024-09-29,32,6,10,61,Annual,6,60
CUST-0287,Savage Inc,Free,0,Asia Pacific,SMB,2024-03-16,7,Churned,2024-05-10,Too expensive,2024-09-19,42,5,4,96,Monthly,2,56
CUST-0288,Johnson Group,Starter,49,North America,SMB,2024-08-25,2,Active,,,2024-10-26,5,1,2,20,Monthly,6,23
CUST-0289,Rodriguez LLC,Starter,49,Europe,SMB,2023-03-29,19,Churned,2023-09-20,Missing features,2024-09-30,31,7,9,63,Monthly,2,62
CUST-0290,"Miller, Joseph and Davis",Pro,299,Latin America,SMB,2023-11-23,11,Active,,,2024-10-29,2,5,8,12,Monthly,22,54
CUST-0291,Henry-Chavez,Free,0,North America,Mid-Market,2023-06-18,16,Active,,,2024-10-07,24,7,1,62,Monthly,3,58
CUST-0292,Herrera LLC,Pro,299,Europe,SMB,2023-07-08,16,Active,,,2024-10-09,22,3,5,51,Annual,8,37
CUST-0293,Watson-Wood,Starter,49,Europe,Mid-Market,2024-02-03,9,Churned,2024-04-27,Too expensive,2024-09-03,58,8,0,99,Monthly,8,31
CUST-0294,Willis Inc,Starter,49,Asia Pacific,SMB,2023-07-21,15,Active,,,2024-10-22,9,5,7,15,Monthly,9,40
CUST-0295,"Moore, Poole and Ingram",Starter,49,North America,Mid-Market,2024-02-06,8,Active,,,2024-10-19,12,4,7,30,Annual,9,49
CUST-0296,Simmons-Rodriguez,Starter,49,North America,SMB,2023-05-18,17,Active,,,2024-10-23,8,2,6,34,Monthly,6,22
CUST-0297,"Olson, Farmer and Mckay",Starter,49,Europe,Enterprise,2024-09-02,1,Active,,,2024-10-18,13,2,6,47,Monthly,16,61
CUST-0298,"Bradshaw, Hoffman and White",Free,0,North America,SMB,2023-10-23,12,Churned,2024-05-01,Poor support,2024-09-12,49,0,5,99,Monthly,2,44
CUST-0299,Howard LLC,Free,0,Europe,Mid-Market,2024-01-29,9,Active,,,2024-10-14,17,7,5,46,Monthly,3,37
CUST-0300,Maxwell Inc,Free,0,North America,Mid-Market,2024-08-01,3,Churned,2024-10-18,Too expensive,2024-10-19,12,2,10,39,Monthly,3,58
CUST-0301,Warren-Phillips,Starter,49,Europe,Enterprise,2024-05-22,5,Active,,,2024-10-27,4,8,10,17,Annual,19,48
CUST-0302,"Mcdonald, Davidson and Floyd",Free,0,North America,Mid-Market,2024-03-27,7,Active,,,2024-10-17,14,3,2,43,Monthly,3,33
CUST-0303,Sanchez-Poole,Pro,299,Latin America,SMB,2023-02-03,21,Active,,,2024-10-19,12,3,1,30,Annual,24,64
CUST-0304,Blair LLC,Pro,299,Asia Pacific,Mid-Market,2024-08-25,2,Active,,,2024-10-03,28,2,7,63,Annual,26,64
CUST-0305,"Rodriguez, Brooks and Horne",Free,0,North America,Mid-Market,2023-07-31,15,Active,,,2024-10-05,26,5,9,73,Monthly,3,27
CUST-0306,Whitaker-Romero,Free,0,Europe,Enterprise,2024-08-09,2,Active,,,2024-10-03,28,1,0,81,Monthly,8,55
CUST-0307,Carter and Sons,Enterprise,1200,Latin America,SMB,2024-02-26,8,Active,,,2024-10-22,9,5,1,22,Annual,67,45
CUST-0308,Mitchell and Sons,Pro,299,Asia Pacific,Mid-Market,2024-02-07,8,Active,,,2024-10-12,19,6,5,39,Annual,16,26
CUST-0309,"Stevens, Mercer and Kline",Free,0,Europe,Enterprise,2023-04-06,19,Active,,,2024-10-07,24,5,7,58,Monthly,8,55
CUST-0310,Santiago-Johnson,Free,0,Asia Pacific,Mid-Market,2023-04-06,19,Active,,,2024-10-16,15,1,10,64,Monthly,4,56
CUST-0311,Cummings Inc,Starter,49,Latin America,SMB,2023-08-12,14,Active,,,2024-10-04,27,2,7,63,Annual,1,54
CUST-0312,Miller-Martinez,Pro,299,North America,SMB,2023-12-18,10,Active,,,2024-10-06,25,7,-2,59,Monthly,14,54
CUST-0313,"Hall, Williams and Hart",Free,0,Middle East,Enterprise,2023-06-11,16,Active,,,2024-10-30,1,4,0,29,Monthly,7,57
CUST-0314,Bell PLC,Pro,299,North America,SMB,2023-10-08,12,Active,,,2024-10-19,12,2,-2,28,Monthly,26,23
CUST-0315,Wagner Inc,Starter,49,Asia Pacific,SMB,2023-11-09,11,Active,,,2024-10-06,25,7,-1,59,Annual,2,46
CUST-0316,Carter-Zamora,Free,0,North America,Mid-Market,2023-08-20,14,Active,,,2024-10-16,15,1,4,58,Monthly,3,52
CUST-0317,Alvarez-Stevens,Pro,299,North America,SMB,2024-05-04,6,Active,,,2024-10-18,13,4,0,44,Annual,7,24
CUST-0318,Knight-Young,Starter,49,North America,Mid-Market,2023-05-17,17,Active,,,2024-10-09,22,0,7,60,Monthly,6,62
CUST-0319,"Smith, Cruz and Collins",Pro,299,Europe,Mid-Market,2024-03-26,7,Active,,,2024-10-24,7,3,-1,18,Monthly,22,46
CUST-0320,"Bolton, Hill and Marquez",Pro,299,Asia Pacific,SMB,2023-05-24,17,Active,,,2024-10-12,19,6,3,38,Annual,3,45
CUST-0321,Wade and Sons,Pro,299,Asia Pacific,SMB,2023-09-11,13,Active,,,2024-10-28,3,0,8,13,Annual,6,38
CUST-0322,Horton Group,Pro,299,North America,SMB,2023-07-30,15,Active,,,2024-10-14,17,0,10,48,Annual,2,23
CUST-0323,Phillips-Williams,Pro,299,North America,Enterprise,2023-09-03,14,Active,,,2024-10-27,4,0,3,15,Annual,45,44
CUST-0324,"Perry, Taylor and Shaw",Enterprise,1200,Europe,SMB,2023-05-16,17,Active,,,2024-10-04,27,2,10,62,Annual,11,26
CUST-0325,Vega and Sons,Starter,49,Asia Pacific,Mid-Market,2023-03-16,19,Churned,2023-06-23,Too expensive,2024-10-08,23,8,10,57,Monthly,7,44
CUST-0326,Raymond-Hodges,Starter,49,North America,SMB,2024-02-16,8,Churned,2024-08-01,Missing features,2024-10-12,19,8,1,49,Annual,2,37
CUST-0327,Miller Group,Enterprise,1200,Asia Pacific,Mid-Market,2023-06-09,17,Active,,,2024-10-18,13,4,9,14,Annual,139,64
CUST-0328,Lewis-Wilson,Starter,49,Europe,Mid-Market,2023-09-02,14,Churned,2023-11-15,Business closed,2024-10-14,17,4,8,37,Annual,10,62
CUST-0329,Kemp PLC,Pro,299,Europe,SMB,2023-06-29,16,Active,,,2024-10-08,23,8,10,49,Annual,13,28
CUST-0330,Johnson-Smith,Pro,299,Asia Pacific,Enterprise,2023-09-23,13,Active,,,2024-10-26,5,1,10,17,Annual,52,59
CUST-0331,Hill and Sons,Pro,299,Middle East,Mid-Market,2023-12-10,10,Active,,,2024-10-22,9,7,5,18,Annual,24,43
CUST-0332,Hayes Inc,Starter,49,North America,SMB,2023-02-26,20,Active,,,2024-10-12,19,1,7,46,Monthly,8,30
CUST-0333,Williams PLC,Pro,299,North America,SMB,2023-04-29,18,Active,,,2024-10-14,17,5,4,53,Annual,15,24
CUST-0334,Weaver Inc,Enterprise,1200,North America,Mid-Market,2023-07-03,16,Active,,,2024-10-03,28,6,1,53,Monthly,244,44
CUST-0335,Raymond Ltd,Free,0,Europe,Mid-Market,2024-03-02,8,Active,,,2024-10-20,11,0,0,39,Monthly,2,56
CUST-0336,Richardson-Porter,Free,0,North America,SMB,2024-06-12,4,Active,,,2024-10-18,13,4,10,49,Monthly,1,43
CUST-0337,"Palmer, Richardson and Martinez",Pro,299,Europe,SMB,2023-12-02,11,Active,,,2024-10-16,15,3,5,40,Monthly,1,63
CUST-0338,Marsh LLC,Starter,49,North America,Enterprise,2024-05-20,5,Active,,,2024-10-06,25,3,0,61,Annual,17,33
CUST-0339,Moore LLC,Free,0,North America,Mid-Market,2024-02-24,8,Churned,2024-08-10,Missing features,2024-09-07,54,4,-1,99,Monthly,4,65
CUST-0340,Villanueva LLC,Free,0,Middle East,SMB,2023-09-01,14,Active,,,2024-10-29,2,4,-1,9,Monthly,1,51
CUST-0341,"Scott, Greer and Lee",Free,0,Europe,Mid-Market,2023-08-26,14,Active,,,2024-10-14,17,1,6,35,Monthly,4,52
CUST-0342,Obrien Group,Free,0,Middle East,SMB,2024-02-08,8,Churned,2024-08-01,Too expensive,2024-09-09,52,4,3,99,Monthly,1,62
CUST-0343,Davis-Carter,Enterprise,1200,North America,Enterprise,2024-02-07,8,Active,,,2024-10-07,24,2,10,43,Monthly,465,33
CUST-0344,Burke Ltd,Pro,299,Europe,SMB,2023-04-22,18,Active,,,2024-10-25,6,1,6,25,Monthly,2,30
CUST-0345,Floyd-Chang,Starter,49,North America,Mid-Market,2023-08-01,15,Active,,,2024-10-16,15,0,1,39,Monthly,8,26
CUST-0346,"Cox, Thompson and Bryant",Pro,299,North America,SMB,2023-12-02,11,Active,,,2024-10-08,23,8,-2,53,Annual,17,51
CUST-0347,Black Group,Pro,299,Europe,Mid-Market,2023-09-24,13,Active,,,2024-10-25,6,3,-1,26,Annual,31,24
CUST-0348,Ellis-Floyd,Starter,49,North America,Mid-Market,2023-05-24,17,Churned,2023-07-24,Poor support,2024-10-07,24,5,8,57,Monthly,8,40
CUST-0349,Howard Group,Starter,49,Middle East,SMB,2023-03-28,19,Active,,,2024-10-22,9,7,10,31,Monthly,9,34
CUST-0350,Mcpherson-Carter,Free,0,Europe,Mid-Market,2023-12-06,11,Churned,2024-08-28,Too expensive,2024-09-15,46,7,-2,99,Monthly,3,24
CUST-0351,Ortega and Sons,Starter,49,Europe,SMB,2024-03-12,7,Active,,,2024-10-24,7,3,8,32,Annual,3,34
CUST-0352,Berry-Fox,Free,0,North America,SMB,2024-02-26,8,Active,,,2024-10-15,16,2,4,45,Monthly,1,24
CUST-0353,"Higgins, Moore and Melendez",Free,0,Europe,Mid-Market,2024-06-22,4,Active,,,2024-10-05,26,7,6,68,Monthly,5,42
CUST-0354,Owens-Garcia,Pro,299,North America,SMB,2023-12-19,10,Active,,,2024-10-14,17,0,3,38,Monthly,11,41
CUST-0355,"Leonard, Robinson and Erickson",Starter,49,Europe,SMB,2023-01-31,21,Active,,,2024-10-06,25,3,0,55,Annual,1,54
CUST-0356,"Greer, Huffman and Wilson",Free,0,Europe,Enterprise,2023-09-04,14,Churned,2024-10-15,Too expensive,2024-10-07,24,6,3,76,Monthly,8,47
CUST-0357,Nielsen Inc,Enterprise,1200,Europe,Mid-Market,2023-06-27,16,Active,,,2024-10-12,19,5,7,31,Annual,291,56
CUST-0358,"Tapia, Oliver and Rios",Starter,49,Middle East,Enterprise,2024-07-30,3,Active,,,2024-10-04,27,7,6,79,Monthly,18,52
CUST-0359,"Higgins, Sanchez and King",Free,0,North America,Mid-Market,2024-05-17,5,Churned,2024-06-30,Too expensive,2024-10-07,24,2,3,74,Monthly,3,38
CUST-0360,Merritt Ltd,Pro,299,Europe,Enterprise,2023-11-28,11,Active,,,2024-10-26,5,1,6,17,Annual,59,24
CUST-0361,Thomas-Rodgers,Pro,299,North America,SMB,2023-03-16,19,Active,,,2024-10-09,22,2,9,43,Annual,9,63
CUST-0362,Smith-Smith,Enterprise,1200,Asia Pacific,Mid-Market,2024-05-13,5,Active,,,2024-10-25,6,5,1,18,Annual,142,34
CUST-0363,Peters Ltd,Pro,299,Asia Pacific,Enterprise,2023-06-29,16,Active,,,2024-10-07,24,6,10,48,Annual,63,40
CUST-0364,Carr Ltd,Enterprise,1200,Latin America,Enterprise,2023-02-03,21,Active,,,2024-10-20,11,3,8,18,Annual,298,44
CUST-0365,Bradford-Vargas,Starter,49,North America,Mid-Market,2024-05-23,5,Active,,,2024-10-07,24,1,9,65,Monthly,10,25
CUST-0366,Edwards Group,Pro,299,North America,Mid-Market,2023-12-10,10,Active,,,2024-10-22,9,5,2,27,Annual,31,63
CUST-0367,Jones PLC,Pro,299,Europe,Mid-Market,2023-01-02,22,Churned,2024-04-24,Poor support,2024-10-11,20,1,5,49,Monthly,43,43
CUST-0368,"Perez, Phillips and Torres",Pro,299,North America,SMB,2024-08-14,2,Active,,,2024-10-09,22,0,2,49,Annual,16,39
CUST-0369,Luna-Hurst,Free,0,North America,SMB,2023-09-25,13,Active,,,2024-10-28,3,1,3,15,Monthly,1,29
CUST-0370,Wallace Inc,Starter,49,North America,Enterprise,2024-09-20,1,Active,,,2024-10-08,23,2,7,87,Annual,16,45
CUST-0371,Scott and Sons,Pro,299,Latin America,Mid-Market,2023-06-10,16,Churned,2023-12-26,Too expensive,2024-10-09,22,4,2,38,Annual,28,49
CUST-0372,Bryan and Sons,Free,0,Latin America,SMB,2023-02-20,20,Active,,,2024-10-13,18,5,-2,56,Monthly,2,47
CUST-0373,"Townsend, Patterson and Miller",Starter,49,North America,SMB,2023-10-29,12,Active,,,2024-10-10,21,4,-1,47,Annual,6,50
CUST-0374,Greene PLC,Starter,49,Europe,Enterprise,2023-04-29,18,Active,,,2024-10-18,13,4,-1,33,Monthly,13,46
CUST-0375,"Cole, Schneider and Bruce",Starter,49,North America,SMB,2024-02-01,9,Active,,,2024-10-02,29,4,1,62,Monthly,3,43
CUST-0376,Wise Group,Pro,299,Asia Pacific,SMB,2024-07-31,3,Active,,,2024-10-06,25,5,10,61,Monthly,21,33
CUST-0377,"Farrell, Campos and Wallace",Starter,49,Europe,Mid-Market,2024-08-26,2,Active,,,2024-10-29,2,7,7,33,Monthly,12,53
CUST-0378,Johnson-Flores,Pro,299,Latin America,Mid-Market,2024-05-02,6,Active,,,2024-10-18,13,8,7,20,Monthly,41,53
CUST-0379,Bradford Ltd,Enterprise,1200,Europe,Enterprise,2024-08-08,2,Active,,,2024-10-11,20,2,1,59,Annual,405,45
CUST-0380,Schwartz Inc,Pro,299,North America,Mid-Market,2023-05-10,18,Churned,2023-07-19,Other,2024-09-24,37,2,7,89,Annual,36,55
CUST-0381,"Maddox, Miller and Cox",Free,0,Latin America,SMB,2023-03-10,20,Churned,2024-10-29,Missing features,2024-10-01,30,8,10,79,Monthly,3,39
CUST-0382,Riley LLC,Starter,49,Europe,Mid-Market,2024-02-29,8,Active,,,2024-10-12,19,1,-1,41,Monthly,11,27
CUST-0383,Thompson-Mathews,Starter,49,Europe,SMB,2023-04-14,18,Active,,,2024-10-03,28,7,7,56,Monthly,6,49
CUST-0384,"Martinez, Garcia and Hurst",Starter,49,North America,Mid-Market,2023-02-08,21,Active,,,2024-10-18,13,6,-2,34,Monthly,10,27
CUST-0385,Patterson and Sons,Starter,49,Latin America,SMB,2023-12-06,11,Active,,,2024-10-29,2,4,2,16,Monthly,2,49
CUST-0386,"Jackson, Stanley and Fitzgerald",Free,0,North America,Enterprise,2024-05-18,5,Active,,,2024-10-09,22,2,2,43,Monthly,7,60
CUST-0387,"Edwards, Palmer and King",Enterprise,1200,Asia Pacific,SMB,2024-03-29,7,Active,,,2024-10-20,11,3,4,23,Monthly,168,33
CUST-0388,Ryan LLC,Pro,299,North America,Mid-Market,2024-06-12,4,Active,,,2024-10-04,27,1,2,67,Annual,25,56
CUST-0389,Moreno-Cain,Pro,299,North America,Enterprise,2024-02-18,8,Active,,,2024-10-03,28,3,-2,48,Annual,55,40
CUST-0390,Burton-Tate,Free,0,Europe,SMB,2024-04-12,6,Churned,2024-08-12,Switched to competitor,2024-10-04,27,6,8,68,Monthly,1,42
CUST-0391,Davis-Madden,Enterprise,1200,Latin America,Mid-Market,2023-02-01,21,Active,,,2024-10-15,16,5,3,27,Annual,190,28
CUST-0392,"Warner, Harrison and Gutierrez",Free,0,North America,SMB,2023-09-22,13,Active,,,2024-10-08,23,0,0,58,Monthly,2,27
CUST-0393,Holt LLC,Pro,299,Asia Pacific,Mid-Market,2023-08-08,15,Active,,,2024-10-10,21,0,5,45,Monthly,20,42
CUST-0394,"Hughes, Miller and Krause",Enterprise,1200,North America,Mid-Market,2023-06-27,16,Active,,,2024-10-30,1,4,9,9,Annual,219,64
CUST-0395,Maldonado-Ward,Enterprise,1200,North America,SMB,2023-10-09,12,Active,,,2024-10-18,13,8,7,31,Monthly,122,40
CUST-0396,Fowler-Avery,Starter,49,Europe,SMB,2023-04-15,18,Churned,2024-06-01,Switched to competitor,2024-09-13,48,1,5,92,Monthly,4,41
CUST-0397,Morales-Smith,Free,0,Middle East,Mid-Market,2023-10-11,12,Active,,,2024-10-03,28,3,0,68,Monthly,3,50
CUST-0398,Davies Inc,Starter,49,Latin America,Mid-Market,2023-09-04,14,Active,,,2024-10-05,26,6,8,71,Monthly,10,60
CUST-0399,Williams-Long,Free,0,Latin America,SMB,2023-05-24,17,Active,,,2024-10-10,21,0,7,50,Monthly,3,49
CUST-0400,"Mclaughlin, Craig and Olsen",Pro,299,Asia Pacific,SMB,2024-08-08,2,Active,,,2024-10-20,11,8,8,35,Annual,9,32
CUST-0401,Welch Group,Pro,299,Europe,SMB,2024-01-03,10,Active,,,2024-10-03,28,7,0,64,Annual,23,50
CUST-0402,"Sanders, Mcintyre and Johnson",Pro,299,Middle East,Enterprise,2024-07-26,3,Active,,,2024-10-25,6,1,1,33,Monthly,62,44
CUST-0403,Dawson-Sanchez,Starter,49,North America,Enterprise,2023-11-11,11,Active,,,2024-10-02,29,7,-2,62,Monthly,11,50
CUST-0404,Stanley and Sons,Pro,299,North America,Enterprise,2024-08-20,2,Active,,,2024-10-11,20,8,-1,57,Annual,50,24
CUST-0405,Swanson-Mcdaniel,Pro,299,North America,SMB,2024-01-26,9,Active,,,2024-10-17,14,6,7,48,Annual,9,44
CUST-0406,Rivera-Evans,Pro,299,Asia Pacific,Mid-Market,2024-04-13,6,Active,,,2024-10-03,28,7,3,64,Monthly,33,61
CUST-0407,"Huff, Reese and Fisher",Starter,49,Asia Pacific,SMB,2023-07-01,16,Active,,,2024-10-29,2,2,5,23,Monthly,4,49
CUST-0408,Lambert-Taylor,Pro,299,Asia Pacific,SMB,2023-04-01,19,Active,,,2024-10-17,14,7,4,32,Annual,17,39
CUST-0409,Henderson LLC,Free,0,Asia Pacific,Mid-Market,2024-06-30,4,Active,,,2024-10-19,12,0,8,60,Monthly,4,62
CUST-0410,"Ashley, Dunn and Contreras",Free,0,Europe,Mid-Market,2023-09-12,13,Churned,2024-04-05,Missing features,2024-10-15,16,2,-1,43,Monthly,3,25
CUST-0411,"Glass, Skinner and Buckley",Pro,299,North America,Enterprise,2023-11-02,12,Active,,,2024-10-16,15,2,3,33,Annual,50,26
CUST-0412,Price Group,Enterprise,1200,North America,Enterprise,2024-05-16,5,Active,,,2024-10-24,7,6,-2,7,Annual,354,64
CUST-0413,Smith LLC,Free,0,Asia Pacific,SMB,2023-05-15,17,Churned,2023-06-25,Switched to competitor,2024-10-11,20,4,10,64,Monthly,1,62
CUST-0414,"Leon, Bray and Abbott",Starter,49,Asia Pacific,Mid-Market,2023-02-19,20,Active,,,2024-10-29,2,0,-2,25,Monthly,8,47
CUST-0415,"Andersen, Peterson and Jones",Pro,299,North America,Mid-Market,2024-03-02,8,Active,,,2024-10-27,4,0,2,7,Monthly,29,45
CUST-0416,"Woods, Guzman and Stewart",Starter,49,Europe,Mid-Market,2023-04-14,18,Active,,,2024-10-22,9,6,-1,26,Monthly,7,54
CUST-0417,Herrera-Jackson,Starter,49,Europe,Mid-Market,2024-09-24,1,Active,,,2024-10-27,4,8,1,41,Monthly,11,65
CUST-0418,Griffith Inc,Starter,49,Europe,Enterprise,2024-02-24,8,Active,,,2024-10-29,2,7,3,8,Monthly,20,32
CUST-0419,Clark-Bailey,Free,0,Europe,Enterprise,2023-01-14,21,Active,,,2024-10-01,30,8,-1,80,Monthly,9,23
CUST-0420,Bond and Sons,Pro,299,North America,Enterprise,2023-04-14,18,Active,,,2024-10-10,21,4,2,51,Monthly,61,31
CUST-0421,"Meyer, Garcia and Hunter",Starter,49,Asia Pacific,SMB,2023-04-13,18,Active,,,2024-10-03,28,1,-1,69,Monthly,4,60
CUST-0422,Campbell-Page,Pro,299,North America,Enterprise,2023-02-16,20,Churned,2023-08-06,Switched to competitor,2024-10-11,20,4,9,44,Annual,60,65
CUST-0423,"Fox, York and Kelley",Free,0,Latin America,Mid-Market,2023-12-17,10,Churned,2024-08-08,Missing features,2024-09-22,39,2,-1,89,Monthly,4,50
CUST-0424,Stout LLC,Free,0,North America,SMB,2023-03-02,20,Active,,,2024-10-03,28,7,10,77,Monthly,1,24
CUST-0425,"Clark, Taylor and Shelton",Starter,49,Latin America,Enterprise,2024-03-24,7,Active,,,2024-10-18,13,2,5,40,Monthly,21,30
CUST-0426,Lewis Inc,Enterprise,1200,North America,SMB,2023-04-26,18,Active,,,2024-10-16,15,5,-2,18,Annual,213,26
CUST-0427,Parrish PLC,Pro,299,Middle East,Enterprise,2024-06-21,4,Active,,,2024-10-12,19,8,6,44,Annual,70,37
CUST-0428,Baker PLC,Pro,299,Asia Pacific,SMB,2024-09-25,1,Active,,,2024-10-09,22,6,0,59,Monthly,14,63
CUST-0429,Campbell Group,Pro,299,North America,Mid-Market,2024-07-25,3,Active,,,2024-10-11,20,7,0,59,Annual,30,45
CUST-0430,Moran-Ortiz,Free,0,Middle East,SMB,2024-05-18,5,Active,,,2024-10-20,11,3,6,45,Monthly,2,45
CUST-0431,"Collins, Bean and Hobbs",Starter,49,Europe,Enterprise,2024-02-17,8,Active,,,2024-10-28,3,7,3,5,Monthly,17,46
CUST-0432,Steele-Morales,Free,0,North America,SMB,2024-05-24,5,Active,,,2024-10-30,1,8,6,27,Monthly,2,58
CUST-0433,Patel-Graham,Free,0,Europe,Mid-Market,2023-04-04,19,Active,,,2024-10-11,20,7,3,44,Monthly,3,24
CUST-0434,"Johnson, Flores and Farley",Starter,49,Europe,Mid-Market,2023-02-25,20,Active,,,2024-10-03,28,7,9,50,Annual,8,60
CUST-0435,Vaughan Inc,Pro,299,Europe,Mid-Market,2024-04-08,6,Active,,,2024-10-06,25,4,6,54,Annual,40,31
CUST-0436,Wood Group,Starter,49,Asia Pacific,SMB,2023-04-19,18,Churned,2023-11-03,Missing features,2024-09-06,55,4,7,99,Monthly,4,65
CUST-0437,Young-Moore,Free,0,North America,SMB,2023-05-04,18,Active,,,2024-10-18,13,6,-2,45,Monthly,2,50
CUST-0438,Harmon and Sons,Enterprise,1200,Europe,Mid-Market,2024-08-25,2,Active,,,2024-10-02,29,8,0,78,Annual,269,45
CUST-0439,Reed and Sons,Enterprise,1200,Europe,Enterprise,2023-01-05,22,Active,,,2024-10-29,2,2,9,5,Annual,439,45
CUST-0440,Perez-Shields,Starter,49,Europe,SMB,2023-05-12,17,Churned,2024-05-12,Switched to competitor,2024-10-01,30,3,2,64,Annual,5,50
CUST-0441,Kelley Ltd,Starter,49,Europe,Enterprise,2023-12-18,10,Active,,,2024-10-16,15,8,2,42,Monthly,17,26
CUST-0442,Kerr Group,Pro,299,Asia Pacific,Mid-Market,2024-07-14,3,Active,,,2024-10-08,23,3,1,49,Annual,19,58
CUST-0443,Mclean-Browning,Free,0,Asia Pacific,Enterprise,2023-10-25,12,Active,,,2024-10-01,30,8,6,63,Monthly,7,30
CUST-0444,"Austin, Golden and Johnson",Pro,299,Europe,SMB,2023-11-27,11,Active,,,2024-10-06,25,6,8,32,Annual,5,55
CUST-0445,"Mason, Mccarthy and Martinez",Pro,299,North America,SMB,2024-06-30,4,Active,,,2024-10-03,28,0,8,60,Annual,15,45
CUST-0446,Alvarado and Sons,Free,0,Middle East,Mid-Market,2023-10-01,13,Active,,,2024-10-25,6,2,-2,30,Monthly,3,47
CUST-0447,Obrien-Ferguson,Pro,299,North America,Enterprise,2023-10-30,12,Active,,,2024-10-13,18,8,1,54,Annual,62,42
CUST-0448,"Cooper, Pacheco and Rogers",Pro,299,Asia Pacific,Mid-Market,2024-07-28,3,Active,,,2024-10-14,17,4,9,46,Annual,33,63
CUST-0449,Crawford-Gonzalez,Pro,299,Europe,SMB,2024-01-26,9,Active,,,2024-10-05,26,4,1,61,Annual,16,39
CUST-0450,Oliver LLC,Starter,49,Asia Pacific,Mid-Market,2024-03-29,7,Active,,,2024-10-01,30,5,10,67,Monthly,8,37
CUST-0451,Smith LLC,Starter,49,North America,Mid-Market,2024-09-09,1,Active,,,2024-10-07,24,2,0,81,Annual,9,29
CUST-0452,Cunningham-Patrick,Pro,299,North America,SMB,2023-05-03,18,Active,,,2024-10-17,14,2,7,30,Annual,1,23
CUST-0453,"Nguyen, Davis and Martin",Pro,299,Latin America,Mid-Market,2023-01-06,22,Active,,,2024-10-08,23,4,5,50,Annual,19,33
CUST-0454,Johnson-Wright,Pro,299,Asia Pacific,Mid-Market,2024-07-17,3,Active,,,2024-10-05,26,2,6,58,Monthly,26,53
CUST-0455,Clark-Taylor,Free,0,North America,SMB,2024-06-01,5,Active,,,2024-10-13,18,5,3,50,Monthly,2,55
CUST-0456,Leon-Kelley,Starter,49,Europe,Enterprise,2023-08-12,14,Active,,,2024-10-11,20,0,-1,48,Monthly,17,46
CUST-0457,Garcia-Robertson,Pro,299,Middle East,Mid-Market,2024-04-01,7,Active,,,2024-10-10,21,5,4,38,Annual,20,57
CUST-0458,"Moreno, Oliver and Williamson",Enterprise,1200,Asia Pacific,SMB,2023-04-27,18,Active,,,2024-10-13,18,8,10,27,Annual,115,29
CUST-0459,"Allen, James and Peck",Starter,49,North America,SMB,2024-06-04,4,Active,,,2024-10-29,2,1,0,17,Monthly,3,38
CUST-0460,Moore Inc,Enterprise,1200,North America,Mid-Market,2024-07-04,3,Active,,,2024-10-10,21,3,8,57,Annual,149,38
CUST-0461,Malone Ltd,Starter,49,Asia Pacific,Mid-Market,2023-04-17,18,Active,,,2024-10-04,27,1,9,55,Monthly,9,50
CUST-0462,"Khan, Martinez and Harrison",Pro,299,North America,SMB,2023-01-25,21,Active,,,2024-10-20,11,2,10,5,Monthly,12,35
CUST-0463,Brewer-Johnson,Free,0,Europe,SMB,2023-03-14,19,Active,,,2024-10-23,8,5,-2,40,Monthly,2,61
CUST-0464,"Green, Lucas and Murphy",Starter,49,Asia Pacific,SMB,2023-05-02,18,Active,,,2024-10-10,21,0,9,46,Monthly,6,40
CUST-0465,Jones-Lewis,Pro,299,Europe,SMB,2024-01-02,10,Active,,,2024-10-27,4,7,4,12,Annual,19,53
CUST-0466,"Lopez, Wilson and Waller",Starter,49,North America,Mid-Market,2023-02-01,21,Active,,,2024-10-13,18,8,2,57,Monthly,9,34
CUST-0467,Terry-Brandt,Enterprise,1200,Asia Pacific,SMB,2023-05-28,17,Active,,,2024-10-02,29,0,6,67,Annual,55,29
CUST-0468,"Valencia, Barnes and Hunter",Pro,299,Europe,SMB,2023-05-25,17,Active,,,2024-10-30,1,8,-1,5,Annual,7,30
CUST-0469,Strickland LLC,Free,0,North America,SMB,2023-12-19,10,Churned,2024-10-06,Too expensive,2024-10-10,21,0,10,60,Monthly,1,26
CUST-0470,Rodriguez Group,Enterprise,1200,North America,Mid-Market,2024-07-16,3,Active,,,2024-10-13,18,4,-1,55,Monthly,392,50
CUST-0471,Castro-Allen,Free,0,North America,SMB,2024-08-17,2,Active,,,2024-10-20,11,1,1,40,Monthly,1,33
CUST-0472,Thompson-Campbell,Free,0,North America,Mid-Market,2024-04-06,6,Active,,,2024-10-09,22,5,10,70,Monthly,3,50
CUST-0473,Wagner-Johnson,Free,0,Asia Pacific,SMB,2024-03-14,7,Active,,,2024-10-20,11,5,0,40,Monthly,1,27
CUST-0474,Morris Ltd,Pro,299,Europe,Mid-Market,2023-12-06,11,Active,,,2024-10-16,15,7,6,40,Monthly,25,65
CUST-0475,Collins-Bradley,Free,0,Europe,SMB,2024-09-13,1,Active,,,2024-10-22,9,1,9,56,Monthly,1,42
CUST-0476,Howell-Richardson,Free,0,North America,Mid-Market,2023-01-20,21,Active,,,2024-10-10,21,6,10,53,Monthly,2,64
CUST-0477,"Garcia, Scott and Smith",Starter,49,Asia Pacific,SMB,2023-02-07,21,Active,,,2024-10-13,18,6,1,53,Monthly,2,44
CUST-0478,Moore-Hart,Pro,299,North America,Mid-Market,2024-08-26,2,Active,,,2024-10-21,10,1,4,27,Annual,17,26
CUST-0479,Miller-Cox,Starter,49,Asia Pacific,Mid-Market,2023-01-11,21,Active,,,2024-10-03,28,2,5,85,Annual,8,57
CUST-0480,Williams-Sullivan,Free,0,Latin America,SMB,2024-08-02,3,Active,,,2024-10-09,22,7,3,59,Monthly,1,56
CUST-0481,Cohen-Williams,Free,0,North America,Enterprise,2024-05-14,5,Active,,,2024-10-22,9,5,4,36,Monthly,7,40
CUST-0482,Grant-Perez,Starter,49,Middle East,SMB,2024-04-10,6,Active,,,2024-10-29,2,8,8,20,Monthly,5,41
CUST-0483,Hunt-Arnold,Pro,299,Europe,Mid-Market,2023-09-27,13,Active,,,2024-10-12,19,1,6,47,Monthly,23,32
CUST-0484,Jones Ltd,Free,0,Latin America,SMB,2023-08-17,14,Active,,,2024-10-19,12,7,7,51,Monthly,2,62
CUST-0485,Webb-Lewis,Free,0,North America,SMB,2023-05-23,17,Active,,,2024-10-23,8,5,7,43,Monthly,1,33
CUST-0486,Marks-Diaz,Pro,299,Latin America,Mid-Market,2023-05-02,18,Active,,,2024-10-17,14,7,8,37,Annual,29,45
CUST-0487,Lowe LLC,Starter,49,North America,Mid-Market,2023-08-04,15,Active,,,2024-10-10,21,2,0,51,Monthly,5,54
CUST-0488,Davis-Levine,Starter,49,North America,SMB,2023-02-10,20,Active,,,2024-10-26,5,2,6,20,Annual,6,36
CUST-0489,Miller-Sutton,Enterprise,1200,Asia Pacific,SMB,2024-09-05,1,Active,,,2024-10-10,21,1,1,71,Annual,82,29
CUST-0490,Mays LLC,Starter,49,North America,SMB,2024-04-27,6,Active,,,2024-10-25,6,2,10,27,Monthly,5,34
CUST-0491,Harris and Sons,Starter,49,North America,SMB,2023-07-06,16,Active,,,2024-10-14,17,1,1,42,Monthly,5,30
CUST-0492,Manning-Juarez,Starter,49,Asia Pacific,Mid-Market,2023-05-16,17,Churned,2023-09-26,Missing features,2024-09-19,42,1,0,99,Monthly,8,37
CUST-0493,"Chavez, Green and Hall",Starter,49,North America,SMB,2024-09-21,1,Active,,,2024-10-02,29,2,7,86,Monthly,5,53
CUST-0494,Johnson-Harrington,Starter,49,Asia Pacific,SMB,2023-01-02,22,Active,,,2024-10-06,25,6,3,48,Monthly,3,23
CUST-0495,Sanchez Inc,Pro,299,Europe,Mid-Market,2024-06-26,4,Active,,,2024-10-05,26,1,4,44,Monthly,37,45
CUST-0496,"Thompson, Mendez and Griffin",Free,0,Latin America,SMB,2024-05-03,6,Active,,,2024-10-01,30,8,4,76,Monthly,2,57
CUST-0497,Reeves-Johnson,Free,0,Europe,SMB,2023-01-06,22,Active,,,2024-10-05,26,3,9,75,Monthly,2,58
CUST-0498,Henderson LLC,Pro,299,Europe,Mid-Market,2024-02-23,8,Active,,,2024-10-26,5,4,6,17,Monthly,19,45
CUST-0499,Collins Ltd,Starter,49,Europe,Mid-Market,2024-01-10,9,Active,,,2024-10-09,22,2,3,49,Monthly,6,51
CUST-0500,Watts Ltd,Starter,49,Europe,Mid-Market,2024-05-10,5,Active,,,2024-10-21,10,6,9,37,Monthly,7,57
CUST-0501,Hester-Burns,Free,0,North America,Mid-Market,2023-05-02,18,Active,,,2024-10-16,15,5,10,50,Monthly,3,30
CUST-0502,"Avila, Dalton and Schmidt",Starter,49,North America,SMB,2023-02-23,20,Active,,,2024-10-10,21,2,5,31,Monthly,5,61
CUST-0503,"Ellis, Norton and Norton",Enterprise,1200,North America,SMB,2024-03-21,7,Active,,,2024-10-22,9,6,7,21,Annual,52,27
CUST-0504,Cummings-Fletcher,Pro,299,North America,Mid-Market,2023-10-21,12,Active,,,2024-10-11,20,2,8,46,Annual,36,26
CUST-0505,Moore Group,Starter,49,North America,Mid-Market,2023-01-11,21,Active,,,2024-10-09,22,8,6,61,Monthly,9,41
CUST-0506,Thomas-Bradley,Pro,299,Europe,Mid-Market,2024-09-21,1,Active,,,2024-10-29,2,2,-1,25,Annual,13,47
CUST-0507,"Lloyd, Price and Murphy",Enterprise,1200,North America,Mid-Market,2024-02-14,8,Active,,,2024-10-18,13,1,6,22,Monthly,185,52
CUST-0508,Rasmussen Inc,Free,0,North America,Mid-Market,2024-07-26,3,Active,,,2024-10-19,12,3,7,49,Monthly,2,55
CUST-0509,"Harper, Williams and White",Enterprise,1200,Europe,Mid-Market,2024-04-10,6,Active,,,2024-10-12,19,8,2,43,Monthly,168,48
CUST-0510,Perry-Myers,Free,0,Latin America,Mid-Market,2023-04-30,18,Active,,,2024-10-22,9,4,9,35,Monthly,3,48
CUST-0511,Johnson-Morris,Starter,49,Asia Pacific,Mid-Market,2024-01-22,9,Active,,,2024-10-06,25,0,5,59,Monthly,7,58
CUST-0512,Tran-Sutton,Free,0,Middle East,Mid-Market,2023-03-11,20,Active,,,2024-10-05,26,3,10,73,Monthly,3,26
CUST-0513,Rodriguez and Sons,Free,0,North America,SMB,2023-12-28,10,Active,,,2024-10-30,1,5,-1,19,Monthly,1,30
CUST-0514,"Davidson, Barnes and Morales",Starter,49,North America,Mid-Market,2023-07-02,16,Active,,,2024-10-19,12,2,9,28,Monthly,7,42
CUST-0515,Baker and Sons,Pro,299,North America,SMB,2023-07-14,15,Active,,,2024-10-24,7,3,7,20,Annual,25,63
CUST-0516,Russell Group,Starter,49,Europe,SMB,2023-04-20,18,Churned,2023-08-08,Switched to competitor,2024-09-09,52,8,-2,99,Annual,7,26
CUST-0517,Green-Martinez,Pro,299,Europe,SMB,2024-01-16,9,Active,,,2024-10-15,16,2,10,50,Monthly,5,50
CUST-0518,Rollins PLC,Enterprise,1200,Europe,SMB,2023-10-14,12,Active,,,2024-10-06,25,6,5,38,Monthly,184,51
CUST-0519,"Watkins, Green and Martinez",Enterprise,1200,Europe,SMB,2023-02-03,21,Active,,,2024-10-18,13,8,5,34,Monthly,7,65
CUST-0520,Cordova-Daniels,Free,0,North America,Mid-Market,2023-01-09,22,Churned,2023-09-11,Missing features,2024-10-15,16,4,0,37,Monthly,3,55
CUST-0521,Williamson-Richard,Starter,49,Europe,SMB,2023-08-31,14,Active,,,2024-10-11,20,5,3,46,Annual,8,44
CUST-0522,Young-Cooper,Pro,299,North America,Mid-Market,2023-10-14,12,Active,,,2024-10-12,19,3,-1,46,Monthly,11,30
CUST-0523,Johnson-Hernandez,Pro,299,Middle East,SMB,2023-08-30,14,Active,,,2024-10-03,28,0,0,54,Annual,18,57
CUST-0524,Mitchell-Gibbs,Starter,49,Asia Pacific,Mid-Market,2023-05-18,17,Active,,,2024-10-03,28,5,10,66,Annual,6,62
CUST-0525,Sanchez-Huynh,Starter,49,North America,SMB,2023-09-14,13,Active,,,2024-10-12,19,4,5,51,Monthly,4,59
CUST-0526,White-Nguyen,Pro,299,North America,SMB,2023-04-09,19,Active,,,2024-10-20,11,8,10,27,Annual,12,33
CUST-0527,French-Greene,Free,0,North America,Mid-Market,2023-01-21,21,Active,,,2024-10-19,12,8,0,54,Monthly,5,30
CUST-0528,Bush PLC,Enterprise,1200,Europe,Mid-Market,2023-10-19,12,Active,,,2024-10-09,22,7,-1,27,Monthly,165,49
CUST-0529,"Crawford, Sullivan and Morrow",Starter,49,Latin America,SMB,2023-10-21,12,Active,,,2024-10-26,5,6,-1,30,Monthly,4,54
CUST-0530,Brewer Group,Free,0,Asia Pacific,Mid-Market,2023-12-18,10,Active,,,2024-10-20,11,6,2,31,Monthly,4,25
CUST-0531,King Inc,Pro,299,North America,SMB,2024-01-07,9,Active,,,2024-10-14,17,3,8,46,Monthly,12,29
CUST-0532,Martinez Inc,Free,0,Middle East,SMB,2023-03-23,19,Churned,2024-06-01,Too expensive,2024-10-17,14,0,-2,42,Monthly,1,55
CUST-0533,"Johnson, Willis and Mcfarland",Pro,299,North America,Enterprise,2024-06-20,4,Active,,,2024-10-28,3,6,2,25,Annual,55,31
CUST-0534,"Johnson, Williams and Greene",Free,0,North America,Mid-Market,2023-10-18,12,Active,,,2024-10-26,5,0,-2,35,Monthly,4,41
CUST-0535,Johnson-Wang,Pro,299,North America,SMB,2023-11-30,11,Active,,,2024-10-16,15,8,0,44,Annual,20,32
CUST-0536,Marquez Group,Starter,49,Latin America,SMB,2024-04-12,6,Active,,,2024-10-10,21,8,2,51,Annual,2,32
CUST-0537,King-Myers,Enterprise,1200,Europe,SMB,2024-05-08,5,Active,,,2024-10-05,26,0,-2,58,Monthly,79,42
CUST-0538,Wiggins Ltd,Starter,49,Europe,Mid-Market,2023-05-20,17,Active,,,2024-10-15,16,7,10,45,Monthly,9,36
CUST-0539,Rodgers LLC,Starter,49,North America,SMB,2023-01-10,22,Active,,,2024-10-05,26,6,6,58,Annual,4,44
CUST-0540,Hill PLC,Starter,49,Asia Pacific,Mid-Market,2023-09-13,13,Active,,,2024-10-07,24,3,2,62,Monthly,8,55
CUST-0541,Rowe-Sellers,Free,0,Asia Pacific,SMB,2023-09-03,14,Active,,,2024-10-05,26,8,10,78,Monthly,1,40
CUST-0542,Anderson-Robles,Free,0,North America,SMB,2023-07-12,15,Active,,,2024-10-25,6,7,7,22,Monthly,1,27
CUST-0543,"White, Jackson and Fuller",Starter,49,Europe,SMB,2024-09-29,1,Active,,,2024-10-20,11,1,2,54,Monthly,2,38
CUST-0544,Durham-Heath,Free,0,North America,SMB,2024-03-24,7,Active,,,2024-10-23,8,3,3,35,Monthly,2,34
CUST-0545,West-Potter,Starter,49,North America,Mid-Market,2024-05-25,5,Active,,,2024-10-16,15,2,-2,42,Monthly,6,62
CUST-0546,Smith LLC,Free,0,Latin America,Mid-Market,2024-02-06,8,Churned,2024-07-05,Too expensive,2024-10-05,26,1,10,65,Monthly,4,57
CUST-0547,Brown-Brown,Pro,299,North America,Mid-Market,2024-01-30,9,Active,,,2024-10-16,15,1,6,35,Annual,29,39
CUST-0548,Hill and Sons,Pro,299,Middle East,Enterprise,2023-08-02,15,Active,,,2024-10-09,22,2,8,72,Monthly,46,30
CUST-0549,Johnson LLC,Pro,299,Europe,SMB,2024-07-16,3,Active,,,2024-10-22,9,3,-1,22,Annual,16,62
CUST-0550,Cantrell and Sons,Free,0,Asia Pacific,Mid-Market,2024-03-20,7,Active,,,2024-10-25,6,6,10,32,Monthly,4,41
CUST-0551,Merritt-Henderson,Free,0,Europe,SMB,2023-02-13,20,Active,,,2024-10-08,23,2,5,49,Monthly,2,61
CUST-0552,Blake-Richardson,Free,0,Europe,SMB,2024-09-25,1,Active,,,2024-10-06,25,2,9,84,Monthly,2,56
CUST-0553,Patterson Group,Starter,49,Asia Pacific,SMB,2023-04-20,18,Churned,2024-01-13,Missing features,2024-09-16,45,3,-2,97,Monthly,3,27
CUST-0554,"Austin, Jordan and Schwartz",Pro,299,Latin America,SMB,2024-01-02,10,Active,,,2024-10-22,9,7,6,11,Annual,8,54
CUST-0555,"Johnston, Morgan and Lopez",Free,0,Europe,Enterprise,2024-05-16,5,Active,,,2024-10-25,6,8,0,25,Monthly,7,63
CUST-0556,Orr-Perez,Free,0,North America,SMB,2023-06-08,17,Active,,,2024-10-04,27,0,10,65,Monthly,1,32
CUST-0557,Hansen and Sons,Starter,49,Asia Pacific,SMB,2024-01-24,9,Active,,,2024-10-02,29,1,8,82,Monthly,2,59
CUST-0558,Hess-Morgan,Enterprise,1200,Europe,Mid-Market,2024-02-01,9,Active,,,2024-10-09,22,4,3,45,Annual,232,59
CUST-0559,Delacruz-Marquez,Starter,49,Latin America,SMB,2023-11-26,11,Churned,2024-09-18,Switched to competitor,2024-10-19,12,7,1,37,Annual,4,31
CUST-0560,Warner-Frazier,Free,0,Asia Pacific,Mid-Market,2024-08-07,2,Active,,,2024-10-18,13,4,-2,47,Monthly,3,32
CUST-0561,Bell Inc,Starter,49,Europe,Enterprise,2024-09-12,1,Active,,,2024-10-30,1,1,5,38,Monthly,16,64
CUST-0562,Burnett LLC,Pro,299,Middle East,SMB,2023-03-04,20,Active,,,2024-10-07,24,5,10,47,Monthly,16,61
CUST-0563,"Johnson, Schneider and Taylor",Pro,299,North America,SMB,2024-09-23,1,Active,,,2024-10-29,2,8,-1,28,Annual,10,60
CUST-0564,Garcia Group,Free,0,North America,Mid-Market,2023-08-25,14,Active,,,2024-10-24,7,2,6,16,Monthly,3,43
CUST-0565,Smith Group,Pro,299,Europe,Mid-Market,2024-03-01,8,Active,,,2024-10-06,25,1,0,48,Annual,26,58
CUST-0566,Taylor LLC,Pro,299,Asia Pacific,Mid-Market,2024-07-17,3,Active,,,2024-10-20,11,7,3,26,Annual,26,24
CUST-0567,Brown-Hayes,Enterprise,1200,Asia Pacific,Mid-Market,2024-07-17,3,Active,,,2024-10-20,11,5,7,32,Monthly,149,23
CUST-0568,"Roberson, Smith and Cooper",Free,0,Europe,Mid-Market,2024-07-12,3,Active,,,2024-10-06,25,5,5,62,Monthly,4,27
CUST-0569,"Martinez, Maldonado and Reilly",Starter,49,Latin America,SMB,2024-02-11,8,Churned,2024-03-20,Other,2024-09-13,48,3,1,99,Monthly,6,24
CUST-0570,"Wilson, Smith and Ramirez",Pro,299,Latin America,Enterprise,2023-01-23,21,Active,,,2024-10-08,23,8,6,48,Annual,56,63
CUST-0571,"Sherman, Navarro and Brooks",Starter,49,North America,Enterprise,2024-08-08,2,Active,,,2024-10-29,2,3,1,21,Annual,18,58
CUST-0572,"Koch, Miles and Ortiz",Free,0,Asia Pacific,Mid-Market,2023-11-04,12,Churned,2024-06-25,Switched to competitor,2024-10-08,23,7,0,62,Monthly,4,38
CUST-0573,Douglas-Walker,Starter,49,Asia Pacific,Mid-Market,2024-08-13,2,Active,,,2024-10-27,4,1,10,23,Annual,8,63
CUST-0574,Evans Group,Free,0,Europe,Enterprise,2023-12-09,10,Active,,,2024-10-04,27,1,10,64,Monthly,8,35
CUST-0575,Arnold PLC,Free,0,North America,SMB,2024-09-08,1,Active,,,2024-10-10,21,8,7,77,Monthly,3,58
CUST-0576,Thompson Group,Free,0,North America,Mid-Market,2024-05-29,5,Active,,,2024-10-26,5,6,5,23,Monthly,4,48
CUST-0577,Hendrix-Olson,Pro,299,North America,SMB,2024-08-12,2,Active,,,2024-10-23,8,7,7,17,Annual,17,61
CUST-0578,"Barton, Castillo and Green",Pro,299,Europe,SMB,2024-07-15,3,Active,,,2024-10-28,3,2,10,23,Annual,20,62
CUST-0579,Jones-Greene,Free,0,Europe,Mid-Market,2024-07-26,3,Active,,,2024-10-18,13,3,1,45,Monthly,3,23
CUST-0580,Gardner LLC,Free,0,Europe,SMB,2024-03-16,7,Active,,,2024-10-01,30,6,4,70,Monthly,1,53
CUST-0581,Castillo-Walker,Starter,49,North America,SMB,2023-07-15,15,Active,,,2024-10-11,20,7,7,41,Monthly,6,62
CUST-0582,Hull Inc,Free,0,North America,SMB,2023-02-15,20,Active,,,2024-10-23,8,1,-1,22,Monthly,1,56
CUST-0583,Nash-Chang,Pro,299,North America,SMB,2023-09-06,14,Active,,,2024-10-01,30,1,2,70,Annual,27,40
CUST-0584,Gregory Ltd,Starter,49,Europe,SMB,2023-01-24,21,Active,,,2024-10-07,24,8,10,68,Monthly,6,63
CUST-0585,"Ramirez, Ball and Gardner",Free,0,Europe,Enterprise,2024-05-09,5,Active,,,2024-10-26,5,8,-2,26,Monthly,8,41
CUST-0586,"Ramirez, Spence and Hall",Free,0,Asia Pacific,SMB,2023-03-03,20,Active,,,2024-10-05,26,7,8,54,Monthly,2,52
CUST-0587,"Jordan, Garcia and Goodman",Enterprise,1200,Europe,SMB,2023-03-10,20,Active,,,2024-10-22,9,4,8,9,Annual,215,37
CUST-0588,Johnson-Sanchez,Starter,49,North America,SMB,2024-01-25,9,Active,,,2024-10-08,23,8,-1,40,Monthly,2,65
CUST-0589,"Jones, Duncan and Garrett",Free,0,North America,Mid-Market,2024-05-27,5,Active,,,2024-10-13,18,5,5,55,Monthly,3,47
CUST-0590,Walker Group,Starter,49,North America,Enterprise,2023-06-10,16,Churned,2024-06-24,Missing features,2024-09-11,50,8,2,99,Monthly,16,41
CUST-0591,"Gallegos, Ellis and Brown",Pro,299,Middle East,Enterprise,2023-09-21,13,Active,,,2024-10-02,29,3,0,84,Annual,54,51
CUST-0592,Graham Group,Free,0,Asia Pacific,Mid-Market,2024-02-07,8,Active,,,2024-10-28,3,3,4,25,Monthly,3,26
CUST-0593,Evans-Bush,Free,0,Europe,SMB,2023-06-06,17,Active,,,2024-10-21,10,2,7,43,Monthly,2,25
CUST-0594,Salazar Ltd,Starter,49,Asia Pacific,Enterprise,2023-07-27,15,Active,,,2024-10-21,10,2,4,27,Annual,18,32
CUST-0595,Evans-Garza,Enterprise,1200,Europe,Enterprise,2023-05-29,17,Active,,,2024-10-12,19,1,0,42,Annual,379,50
CUST-0596,"Smith, Campbell and Hernandez",Free,0,North America,Enterprise,2023-05-30,17,Active,,,2024-10-06,25,6,2,60,Monthly,9,48
CUST-0597,Reynolds Ltd,Starter,49,Asia Pacific,Mid-Market,2023-10-08,12,Active,,,2024-10-24,7,4,7,30,Annual,5,52
CUST-0598,"Daniels, Smith and Jackson",Starter,49,Asia Pacific,SMB,2023-08-25,14,Active,,,2024-10-23,8,7,0,31,Monthly,1,51
CUST-0599,"Stephens, Martinez and Young",Starter,49,Europe,SMB,2024-09-11,1,Active,,,2024-10-10,21,3,1,58,Monthly,5,35
CUST-0600,Ford Ltd,Free,0,North America,Mid-Market,2023-01-16,21,Active,,,2024-10-17,14,3,10,55,Monthly,3,43
"""
MONTHLY   = """month,churned,mrr_lost,churn_rate
2023-06,2,49,0.33
2023-07,2,348,0.33
2023-08,2,348,0.33
2023-09,5,98,0.83
2023-10,2,49,0.33
2023-11,5,196,0.83
2023-12,3,299,0.5
2024-01,4,98,0.67
2024-02,4,98,0.67
2024-03,5,147,0.83
2024-04,3,348,0.5
2024-05,4,98,0.67
2024-06,10,147,1.67
2024-07,4,49,0.67
2024-08,10,98,1.67
2024-09,4,446,0.67
2024-10,6,299,1.0
"""

df = pd.read_csv(io.StringIO(CUSTOMERS))
mo = pd.read_csv(io.StringIO(MONTHLY))

import matplotlib.pyplot as plt

DARK="#1F3864"; GRAY="#9a9a94"
contract_churn  = df.groupby("ContractType").apply(lambda x: (x["Status"]=="Churned").sum()/len(x)*100)
contract_counts = df.groupby("ContractType").size()
plan_order = ["Free","Starter","Pro","Enterprise"]

fig, axes = plt.subplots(1,2, figsize=(14,5), facecolor="#f5f4f0")
fig.suptitle("Churn by Contract Type", fontsize=15, fontweight="bold", color=DARK, y=1.02)
plt.subplots_adjust(wspace=0.35, left=0.07, right=0.97, top=0.93, bottom=0.12)

ax = axes[0]; ax.set_facecolor("white")
bars = ax.bar(contract_churn.index, contract_churn.values,
              color=["#378ADD","#1D9E75"], width=0.4, zorder=3, edgecolor="white", linewidth=1.5)
for bar, val, count in zip(bars, contract_churn.values, contract_counts.values):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.25,
            f"{val:.1f}%", ha="center", fontsize=14, fontweight="bold", color=DARK)
    ax.text(bar.get_x()+bar.get_width()/2, -1.4, f"n={count:,}", ha="center", fontsize=9, color=GRAY)
ax.set_title("Churn Rate", fontsize=12, fontweight="bold", color=DARK, pad=10)
ax.set_ylabel("Churn Rate (%)", fontsize=11, color=GRAY, labelpad=10)
ax.set_ylim(bottom=0, top=contract_churn.max()+4)
ax.spines[["top","right"]].set_visible(False); ax.spines[["left","bottom"]].set_color("#e0e0e0")
ax.tick_params(colors=GRAY, labelsize=11); ax.grid(axis="y", color="#f0f0f0", linewidth=1, zorder=0)

ax2 = axes[1]; ax2.set_facecolor("white")
x = range(len(plan_order)); width = 0.35
for i,(ctype,color) in enumerate([("Monthly","#378ADD"),("Annual","#1D9E75")]):
    subset = df[df["ContractType"]==ctype]
    rates  = subset.groupby("Plan").apply(lambda s: (s["Status"]=="Churned").sum()/len(s)*100).reindex(plan_order).fillna(0)
    bars   = ax2.bar([xi+i*width for xi in x], rates.values, width=width,
                     label=ctype, color=color, zorder=3, edgecolor="white", linewidth=1)
    for bar, val in zip(bars, rates.values):
        if val>0:
            ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.2,
                     f"{val:.0f}%", ha="center", fontsize=8, color=DARK)
ax2.set_title("Churn Rate by Plan & Contract", fontsize=12, fontweight="bold", color=DARK, pad=10)
ax2.set_ylabel("Churn Rate (%)", fontsize=11, color=GRAY, labelpad=10)
ax2.set_xticks([xi+width/2 for xi in x]); ax2.set_xticklabels(plan_order, fontsize=10)
ax2.legend(fontsize=10, framealpha=0.9, edgecolor="#e0e0e0")
ax2.spines[["top","right"]].set_visible(False); ax2.spines[["left","bottom"]].set_color("#e0e0e0")
ax2.tick_params(colors=GRAY); ax2.grid(axis="y", color="#f0f0f0", linewidth=1, zorder=0)
plt.savefig("08_churn_by_contract.png", dpi=150, bbox_inches="tight", facecolor="#f5f4f0")
print("Saved: 08_churn_by_contract.png"); plt.show()
