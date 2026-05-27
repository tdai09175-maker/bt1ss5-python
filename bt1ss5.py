quantity = int(input('Nhập số lượng chi nhánh:'));
month = 3;
for branche in range(1,quantity+1):
    for month in range(1,month+1):
      revenue =  input(f'Nhập doanh thu chi nhánh {branche}-Tháng {month}:');

print('============Kết quả==================');
for branche in range(1,quantity+1):
   for month in range(1,month+1):
      print(f'Chi nhánh {branche}, tháng {month}:{revenue}');