param ([string]$Day)

Copy-Item -Path ".\src\advent_of_code_2026\solutions\day.py" -Destination ".\src\advent_of_code_2026\solutions\day$Day.py"
Copy-Item -Path ".\tests\test_day.py" -Destination ".\tests\test_day$Day.py"
New-Item -Path ".\data\inputs\${Day}_test.txt" -ItemType File