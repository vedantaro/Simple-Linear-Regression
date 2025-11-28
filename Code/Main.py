import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import math
import numpy as np
# --- Value formatting function ---
def Value_Format(x, pos):
    if abs(x) >= 1e9: return f'{x/1e9:.1f}B'
    elif abs(x) >= 1e6: return f'{x/1e6:.1f}M'
    elif abs(x) >= 1e3: return f'{x/1e3:.1f}K'
    else: return f'{x:.0f}'

# --- Load Data ---
Data = pd.read_excel('Revenue.xlsx', sheet_name='Revenue')
Data = Data[['Year', 'Custom Revenue', 'Company Name']]  # Select specific columns

# --- Filter Company ---
Company_Name = 'Sony' # Eastman Kodak Company, BlackBerry, Nokia, Yahoo, IBM, Sony
Data = Data[Data['Company Name'] == Company_Name]

# --- Simple Linear Regression ---
Mean_X = Data['Year'].mean()
Mean_Y = Data['Custom Revenue'].mean()

Deviation_X = Data['Year'] - Mean_X
Deviation_Y = Data['Custom Revenue'] - Mean_Y

Product_Of_Deviation = Deviation_X * Deviation_Y
Sum_Of_Product_Deviation = Product_Of_Deviation.sum()
Deviation_X_Square = Deviation_X**2

# --- Slope & Intercept ---
M = Sum_Of_Product_Deviation / Deviation_X_Square.sum()
B = Mean_Y - (M * Mean_X)
print(f'Slope: {M:.2f}, Intercept: {B:.2f}')

# -- Next Years Prediction ---
Next_Year = pd.Series([Data['Year'].max() + i for i in range(1,6)])
Next_Year_Pred = M * Next_Year + B

# --- Appending Data To Excel --
DF = pd.DataFrame({'Company Name': Company_Name, 'Year':Next_Year, 'Revenue':Next_Year_Pred})
with pd.ExcelWriter('Revenue.xlsx', engine='openpyxl', mode='a',if_sheet_exists='overlay') as Writer:
    if 'Predicted Revenue' in Writer.book.sheetnames:
        Existing_DF = pd.read_excel('Revenue.xlsx', sheet_name='Predicted Revenue')       
        DF = pd.concat([Existing_DF, DF], ignore_index=True)          
    DF.to_excel(Writer, sheet_name='Predicted Revenue', index=False)

# --- Plotting ---
plt.figure(figsize=(16,4))
plt.figtext(0.5, 0.02, Company_Name, ha='center', fontsize=14)

# 1️⃣ Actual Revenue Plot
plt.subplot(1,3,1)
plt.plot(Data['Year'], Data['Custom Revenue'], color='black', marker='o', label='Actual Revenue')
plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(Value_Format))
plt.gca().xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.xlabel('Year')
plt.ylabel('Revenue')
plt.title('Actual Revenue')
plt.legend()

# 2️⃣ Linear Regression Plot
plt.subplot(1,3,2)
plt.scatter(Data['Year'], Data['Custom Revenue'], color='black', label='Actual Revenue')

Y_pred = M * Data['Year'] + B
plt.plot(Data['Year'], Y_pred, color='red', label='Y = mx + b')
plt.gca().xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(Value_Format))
plt.xlabel('Year')
plt.ylabel('Revenue')
plt.title('Linear Regression')
plt.legend()

# 3️⃣ Next 5 Year Prediction

plt.subplot(1,3,3)
plt.bar(Next_Year, Next_Year_Pred, color='#800080', label='Next 5 Year Prediction')
plt.gca().xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(Value_Format))
plt.xlabel('Year')
plt.ylabel('Revenue')
plt.title('Future Prediction')
plt.legend()

plt.tight_layout()
plt.show()



