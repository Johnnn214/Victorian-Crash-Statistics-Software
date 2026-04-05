import wx
import matplotlib.pyplot as plt
import pandas as pd
import wx.grid

EVEN_ROW_COLOUR = '#CCE6FF'
GRID_LINE_COLOUR = '#ccc'

app = wx.App()


class index(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(540, 280))
        self.index()
# Frame for the index
    def index(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Index")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# panel for the index
# adding title for the Frame

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button1 = wx.Button(pa, label="Show alcohol chart")
        Show_Data_Button2 = wx.Button(pa, label="Show alcohol chart 2")
        buttonsize.Add(Show_Data_Button1, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        buttonsize.Add(Show_Data_Button2, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Create_Chart_Button1 = wx.Button(pa, label="Accidents in each hour chart")
        Create_Chart_Button2 = wx.Button(pa, label="Severity Analysis")
        buttonsize.Add(Create_Chart_Button1, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        buttonsize.Add(Create_Chart_Button2, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Create_Chart_Button3 = wx.Button(pa, label="Display date data")
        Create_Chart_Button4 = wx.Button(pa, label="Display the filter data")
        buttonsize.Add(Create_Chart_Button3, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        buttonsize.Add(Create_Chart_Button4, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
        
# adding buttons on the for each diffrent functions
        self.Bind(wx.EVT_BUTTON, self.onshow1, Show_Data_Button1)
        self.Bind(wx.EVT_BUTTON, self.onshow2, Show_Data_Button2)
        self.Bind(wx.EVT_BUTTON, self.oncreate1, Create_Chart_Button1)
        self.Bind(wx.EVT_BUTTON, self.oncreate2, Create_Chart_Button2)
        self.Bind(wx.EVT_BUTTON, self.oncreate3, Create_Chart_Button3)
        self.Bind(wx.EVT_BUTTON, self.oncreate4, Create_Chart_Button4)
# binding the buttons to its designated Functions

        pa.SetSizerAndFit(rows)
        self.Show(True)

    def onshow1(self, event):
        shows1 = showchart1(None, "Alcohol Analysis Chart")

    def onshow2(self, event):
        shows2 = showchart2(None, "Alcohol Analysis Chart 2")

    def oncreate1(self, event):
        creates1 = showchart3(None, "Accident Each Hour per Day Chart")

    def oncreate2(self, event):
        creates2 = showchart4(None, "Severity Analysis Chart")

    def oncreate3(self, event):
        creates3 = showdata1(None, "Display Date Data")

    def oncreate4(self, event):
        creates4 = showdata2(None, "Display Filtered Data")

# adding titles for each functions and connecting to other frame


class showchart1(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(540, 280))
        self.show()
# frame for the first functions
    def show(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Input Dates")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# panel for the first functions
# adding label for the frame

        wordsize = wx.BoxSizer(wx.HORIZONTAL)
        self.text1 = wx.TextCtrl(pa)
        self.text2 = wx.TextCtrl(pa)
        wordsize.Add(self.text1, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text2, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        rows.Add(wordsize, 2, wx.ALIGN_CENTER)
#adding inputs for the dates

        wordsize1 = wx.BoxSizer(wx.HORIZONTAL)
        text1= wx.StaticText(pa, label="Date 1")
        font = text1.GetFont()
        font.PointSize += 9
        text1.SetFont(font)

        text2 = wx.StaticText(pa, label="Date 2")
        font = text2.GetFont()
        font.PointSize += 9
        text2.SetFont(font)

        wordsize1.Add(text1, 1, wx.ALIGN_TOP | wx.ALL, border= 15)
        wordsize1.Add(text2, 1, wx.ALIGN_TOP | wx.ALL, border= 15)
        rows.Add(wordsize1, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button = wx.Button(pa, label="Show the data")
        buttonsize.Add(Show_Data_Button, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
        
# adding buttons and text for the frame
        self.Bind(wx.EVT_BUTTON, self.showdata, Show_Data_Button)
# binding button to showdata function
        pa.SetSizerAndFit(rows)
        self.Show(True)

    def showdata(self, event):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')

        date1 = self.text1.Value
        date2 = self.text2.Value
        
# selecting dates that is binded to inputs

        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)
        df = df.loc[mask]
# extracting the desired period from the dataframe

        df1 = df.groupby('ALCOHOLTIME')
#grouping ALCOHOLTIME collumn
        df1 = df1.get_group("Yes")
# extracting all the alcohol related accident informations
        df1 = df1.groupby('ACCIDENT_TYPE').count()
# grouping the accident types 
        df1['NO_ACC'] = df1['OBJECTID']
        df2 = df1['NO_ACC']
        df2 = df2.reset_index()

        df2 = df2.values.tolist()
        l1 = []
        l2 = []
        for y in df2:
            l1.append(y[0])
        for y in df2:
            l2.append(y[1])
# appending datas to list for plotting
        plt.bar(l1, l2, color=(0.2, 0.4, 0.6, 0.6))
        plt.title('Accident Type Invoving Alcohol')
        plt.xticks(l1, color='black', rotation=15 , fontsize='10',
                   horizontalalignment='right')
        plt.ylabel('freq')
        plt.xlabel('accident types')
        plt.legend()
        plt.show()
# plotting chart for accident types involving alcohol
        
        def checkstr(l):
            if all(isinstance(item, str) for item in l):
                return True
            else:
                return False
# function for checking if the appended info are types str for plot above
        def checksint(l):
            if all(isinstance(item, int) for item in l):
                return True
            else:
                return False
# function for checking if the appended info are types int for plot above

class showchart2(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(540, 280))
        self.show2()
# frame for the second Function
    def show2(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Input Dates")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# adding Test for the tittle
        wordsize = wx.BoxSizer(wx.HORIZONTAL)
        self.text1 = wx.TextCtrl(pa)
        self.text2 = wx.TextCtrl(pa)
        wordsize.Add(self.text1, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text2, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        rows.Add(wordsize, 2, wx.ALIGN_CENTER)

        wordsize1 = wx.BoxSizer(wx.HORIZONTAL)
        text1 = wx.StaticText(pa, label="Date 1")
        font = text1.GetFont()
        font.PointSize += 9
        text1.SetFont(font)

        text2 = wx.StaticText(pa, label="Date 2")
        font = text2.GetFont()
        font.PointSize += 9
        text2.SetFont(font)

        wordsize1.Add(text1, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        wordsize1.Add(text2, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        rows.Add(wordsize1, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button = wx.Button(pa, label="Show the data")
        buttonsize.Add(Show_Data_Button, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
# adding buttons  and texts
        self.Bind(wx.EVT_BUTTON, self.showdata, Show_Data_Button)
# binding to the showdata function
        pa.SetSizerAndFit(rows)
        self.Show(True)

    def showdata(self, event):

        df = pd.read_csv('cRAsh Statistics Victoria.csv')
# making dataframe
        date1 = self.text1.Value
        date2 = self.text2.Value
# selecting dates that is binded to inputs

        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)
        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        df0 = df0.loc[mask]
        df1 = df0.reset_index()
        df1 = df1.join(df['ALCOHOLTIME'])
        yesfilter = df1['ALCOHOLTIME'] == 'Yes'
        nofilter = df1['ALCOHOLTIME'] == 'No'
        
# separating the alcohol and non alcohol realated accident   
        df2 = df1[yesfilter]
        df3 = df1[nofilter]

        l1 = []
        l2 = []
        l3 = []

        df2 = df2.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).ALCOHOLTIME.count()
# grouping by each month
        df2 = df2.reset_index()
        df2 = df2.values.tolist()
        for y in df2:
            l1.append(y[1])
# appending data into a list for plotting

        df3 = df3.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).ALCOHOLTIME.count()
# grouping by each month
        df3 = df3.reset_index()
        df3 = df3.values.tolist()
        for y in df3:
            l2.append(y[1])
        for y in df3:
            l3.append(y[0])
# appending datas into a list for plotting

        alcoholp = [x / y for x, y in zip(map(int, l1), map(int, l2))]
        alcoholp2 = [round(num, 2) for num in alcoholp]
# rounding the datas into a list for plotting
        import matplotlib.pyplot as plt
        plt.plot(l3, alcoholp2)
        plt.title('Alcohol related accident percentage per months')
        plt.xlabel('Date')
        plt.ylabel('Alcohol related accident percentage')
        plt.show()
# plotting chart for alcohol related accident percentage 

class showchart3(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(540, 280))
        self.create1()
# frame for 3rd function
    def create1(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Input Dates")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# making panel and text(tittle)

        wordsize = wx.BoxSizer(wx.HORIZONTAL)
        self.text1 = wx.TextCtrl(pa)
        self.text2 = wx.TextCtrl(pa)
        wordsize.Add(self.text1, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text2, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        rows.Add(wordsize, 2, wx.ALIGN_CENTER)
#adding inputs for the dates
        wordsize1 = wx.BoxSizer(wx.HORIZONTAL)
        text1 = wx.StaticText(pa, label="Date 1")
        font = text1.GetFont()
        font.PointSize += 9
        text1.SetFont(font)

        text2 = wx.StaticText(pa, label="Date 2")
        font = text2.GetFont()
        font.PointSize += 9
        text2.SetFont(font)
# adding text
        wordsize1.Add(text1, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        wordsize1.Add(text2, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        rows.Add(wordsize1, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button = wx.Button(pa, label="Show the data")
        buttonsize.Add(Show_Data_Button, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
# adding buttoms
        self.Bind(wx.EVT_BUTTON, self.showchart, Show_Data_Button)
# binding button to showchart function
        pa.SetSizerAndFit(rows)
        self.Show(True)

    def showchart(self, event):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')
# making DaTaframe

        date1 = self.text1.Value
        date2 = self.text2.Value
# dates which is binded to the input 

        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)
# selecting desired dates
        l1 = []
        df['NEW_DATE'] = df['ACCIDENT_DATE'] + ' ' + df['ACCIDENT_TIME']
        df1 = pd.to_datetime(df['NEW_DATE'], format='%d/%m/%Y %H.%M.%S')
# adding the date and time collumn
        df1 = df1.loc[mask]
        df1 = df1.reset_index()
        df1 = df1.groupby(pd.Grouper(key='NEW_DATE', freq='H')).count()
# grouping dates by hours and counting the accidents 
        df1 = df1.reset_index()
        df2 = pd.to_datetime(df1['NEW_DATE'], format='%d/%m/%Y %H.%M.%S')
        df2 = [d.time() for d in df2]
        df2 = pd.DataFrame({'TIME': df2})
        df2 = df2.join(df1['index'])
        df2 = df2.groupby('TIME').mean()
        df2 = df2.reset_index()
        df2 = df2.values.tolist()

        for y in df2:
            l1.append(y[1])
        r1 = list(range(0, 24))
# appending data to a list for the plot

        r2 = [round(num, 2) for num in l1]
        import matplotlib.pyplot as plt
        plt.bar(r1, r2)
# plotting the data
        plt.title('Ave no. of Accident in each hour of the day')
        plt.xlabel('Hours')
        plt.ylabel('no. of Accident')
        values= ["12 am","1 am","2 am","3 am","4 am","5 am","5 am","7 am","8 am","9 am","10 am",
                 "11 am","12 pm","1 pm","2 pm","3 pm","4 pm","5 pm","6 pm","7 pm","8 pm","9 pm","10 pm",
                 "11 pm"]
        plt.xticks(r1, values, color='black', rotation=45 , fontsize='10',
                   horizontalalignment='right')
# changing the 24 hours time to am, pm
        plt.legend()
        plt.show()
# showing plot for the number of accident each hour in a day 


class showchart4(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(540, 280))
        self.create2()
# frame for function 4
    def create2(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Input Dates")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# pannels and text (tittle)
        wordsize = wx.BoxSizer(wx.HORIZONTAL)
        self.text1 = wx.TextCtrl(pa)
        self.text2 = wx.TextCtrl(pa)
        wordsize.Add(self.text1, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text2, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        rows.Add(wordsize, 2, wx.ALIGN_CENTER)
# adding input  box
        wordsize1 = wx.BoxSizer(wx.HORIZONTAL)
        text1 = wx.StaticText(pa, label="Date 1")
        font = text1.GetFont()
        font.PointSize += 9
        text1.SetFont(font)

        text2 = wx.StaticText(pa, label="Date 2")
        font = text2.GetFont()
        font.PointSize += 9
        text2.SetFont(font)
# adding text 
        wordsize1.Add(text1, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        wordsize1.Add(text2, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        rows.Add(wordsize1, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button = wx.Button(pa, label="Show the data")
        buttonsize.Add(Show_Data_Button, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
# adding button
        self.Bind(wx.EVT_BUTTON, self.showchart, Show_Data_Button)
# binding button to showchart function
        pa.SetSizerAndFit(rows)
        self.Show(True)

    def showchart(self, event):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')
# making dataframe
        date1 = self.text1.Value
        date2 = self.text2.Value
# binded to the input box
        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)
# selecting desired dates

        df11 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        df11 = df11.loc[mask]
        df10 = df11.reset_index()
        df10 = df10.join(df['SEVERITY'])

        filter1 = df10['SEVERITY'] == 'Fatal accident'
        filter2 = df10['SEVERITY'] == 'Other injury accident'
        filter3 = df10['SEVERITY'] == 'Serious injury accident'
# filtering severity collumn 
        df1l1 = []
        df1l2 = []
        df2l1 = []
        df2l2 = []
        df3l1 = []
        df3l2 = []

        df1 = df10[filter1]
        df2 = df10[filter2]
        df3 = df10[filter3]

        print(df1, df2, df3)

        df1 = df1.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).count()
        df1 = df1.reset_index()
        df1 = df1.values.tolist()
        for y in df1:
            df1l1.append(y[0])
        for y in df1:
            df1l2.append(y[1])

        df2 = df2.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).count()
        df2 = df2.reset_index()
        df2 = df2.values.tolist()
        for y in df2:
            df2l1.append(y[0])
        for y in df2:
            df2l2.append(y[1])

        df3 = df3.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).count()
        df3 = df3.reset_index()
        df3 = df3.values.tolist()
        for y in df3:
            df3l1.append(y[0])
        for y in df3:
            df3l2.append(y[1])
# filtering each severity by moths and appending data to list for plotting

        import matplotlib.pyplot as plt

        plt.scatter(df1l1, df1l2, label="Fatal accident")
        plt.scatter(df2l1, df2l2, label="Other injury accident")
        plt.scatter(df3l1, df3l2, label="Serious injury accident")
        plt.title('No of different types severity per month')
        plt.xticks(df1l1, color='black', rotation=90, fontsize='7',
                   horizontalalignment='right')
        plt.xlabel('Date')
        plt.ylabel('severity')
        plt.legend()
        plt.show()
# plotting the datas
# severity chart ( own insight)

class showdata1(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(540, 280))
        self.create3()
# frame for the function 5
    def create3(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Input Dates")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# panel and text (tittle)

        wordsize = wx.BoxSizer(wx.HORIZONTAL)
        self.text1 = wx.TextCtrl(pa)
        self.text2 = wx.TextCtrl(pa)
        wordsize.Add(self.text1, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text2, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        rows.Add(wordsize, 2, wx.ALIGN_CENTER)
# adding input box
        wordsize1 = wx.BoxSizer(wx.HORIZONTAL)
        text1 = wx.StaticText(pa, label="Date 1")
        font = text1.GetFont()
        font.PointSize += 9
        text1.SetFont(font)

        text2 = wx.StaticText(pa, label="Date 2")
        font = text2.GetFont()
        font.PointSize += 9
        text2.SetFont(font)
# adding text 
        wordsize1.Add(text1, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        wordsize1.Add(text2, 1, wx.ALIGN_TOP | wx.ALL, border=15)
        rows.Add(wordsize1, 1, wx.ALIGN_CENTER)

        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button = wx.Button(pa, label="Show the data")
        buttonsize.Add(Show_Data_Button, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
# adding button 
        self.Bind(wx.EVT_BUTTON, self.datatable, Show_Data_Button)
# binding buttoms to the datatable function
        pa.SetSizerAndFit(rows)
        self.Show(True)

    def datatable(self, event):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')
# making dataframe
        date1 = self.text1.Value
        date2 = self.text2.Value
# binded to the input box
        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)
        dfx = df.loc[mask]
# selecting desired dates
        table = DataTable(dfx)
# putting the dataframe to DataTable class 

        grid = wx.grid.Grid(self, -1)
        grid.SetTable(table, takeOwnership=True)
        grid.AutoSizeColumns()

        mainSizer = wx.BoxSizer(wx.VERTICAL)
        sizer = wx.BoxSizer(wx.HORIZONTAL)

        sizer.Add(grid, 0, wx.EXPAND)

        sizerbtns = wx.BoxSizer(wx.HORIZONTAL)

        mainSizer.Add(sizer, 0, wx.ALL, 5)
        mainSizer.Add(sizerbtns, 0, wx.CENTER)

        sizer.SetSizeHints(self)
        self.SetSizerAndFit(mainSizer)
# displaying data from selected dates

class DataTable(wx.grid.GridTableBase):
    def __init__(self, data=None):
        wx.grid.GridTableBase.__init__(self)
        self.headerRows = 1
        if data is None:
            data = pd.DataFrame()
        self.data = data

    def GetNumberRows(self):
        return len(self.data)
# checking the len of the row of the dataframe
    def GetNumberCols(self):
        return len(self.data.columns) + 1
# checking the len of the colums of the dataframe
    def GetValue(self, row, col):
        if col == 0:
            return self.data.index[row]
        return self.data.iloc[row, col - 1]

    def SetValue(self, row, col, value):
        self.data.iloc[row, col - 1] = value
# setting row value
    def GetColLabelValue(self, col):
        if col == 0:
            if self.data.index.name is None:
                return 'Index'
            else:
                return self.data.index.name
        return str(self.data.columns[col - 1])
# returning column names
    def GetTypeName(self, row, col):
        return wx.grid.GRID_VALUE_STRING
# returns all info
    def GetAttr(self, row, col, prop):
        attr = wx.grid.GridCellAttr()
        if row % 2 == 1:
            attr.SetBackgroundColour(EVEN_ROW_COLOUR)
        return attr
# setting bacround colour

class showdata2(wx.Frame):
    def __init__(self, parent, title):
        wx.Frame.__init__(self, parent, title=title, size=(750, 500))
        self.create4()
# frame for function 6
    def create4(self):
        pa = wx.Panel(self)
        rows = wx.BoxSizer(wx.VERTICAL)
        head = wx.StaticText(pa, label="Input dates and keywords")
        font = head.GetFont()
        font.PointSize += 20
        font = font.Bold()
        head.SetFont(font)
        rows.Add(head, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
        ky = wx.StaticText(pa, label="Keywords: collision with a fixed object , "
                                     "collision with vehicle , fall from or in moving vehicle, "
                                     "no collision and no object struck,"
                                     " other accident ,struck pedestrian,struck animal, "
                                     "vehicle overturned (no collision),collision with some other object")
        font1 = ky.GetFont()
        font1.PointSize += 2
        ky.SetFont(font1)
        rows.Add(ky, 1, wx.ALIGN_CENTER | wx.BOTTOM, border=10)
# panel and text(tittle and the keywords)
        wordsize = wx.BoxSizer(wx.HORIZONTAL)
        self.text1 = wx.TextCtrl(pa)
        self.text2 = wx.TextCtrl(pa)
        self.text3 = wx.TextCtrl(pa)
        wordsize.Add(self.text1, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text2, 1, wx.ALIGN_BOTTOM | wx.ALL, border=10)
        wordsize.Add(self.text3, 1, wx.ALIGN_BOTTOM| wx.ALL, border=10)
        rows.Add(wordsize, 2, wx.ALIGN_CENTER)
# addinf inpit box for the dates and keywords
        wordsize1 = wx.BoxSizer(wx.HORIZONTAL)
        text1= wx.StaticText(pa, label="Date 1")
        font = text1.GetFont()
        font.PointSize += 9
        text1.SetFont(font)

        text2 = wx.StaticText(pa, label="Date 2")
        font = text2.GetFont()
        font.PointSize += 9
        text2.SetFont(font)

        text3 = wx.StaticText(pa, label="Keywords")
        font = text3.GetFont()
        font.PointSize += 9
        text3.SetFont(font)

        wordsize1.Add(text1, 1, wx.ALIGN_TOP | wx.ALL, border= 11)
        wordsize1.Add(text2, 1, wx.ALIGN_TOP | wx.ALL, border= 11)
        wordsize1.Add(text3, 1, wx.ALIGN_TOP | wx.ALL, border= 11)
        rows.Add(wordsize1, 1, wx.ALIGN_CENTER)
# adding text 
        buttonsize = wx.BoxSizer(wx.HORIZONTAL)
        Show_Data_Button = wx.Button(pa, label="Show the data")
        buttonsize.Add(Show_Data_Button, 1, wx.ALIGN_CENTER | wx.ALL, border=10)
        rows.Add(buttonsize, 1, wx.ALIGN_CENTER)
# adding buttons 
        self.Bind(wx.EVT_BUTTON, self.showdata, Show_Data_Button)
# binding the button to showdata function
        pa.SetSizerAndFit(rows)
        self.Show(True)

    def showdata(self, event):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')
# making the dataframe
        df['ACCIDENT_TYPE'] = df['ACCIDENT_TYPE'].str.lower()
# setting all data in ACCIDENT_TYPE column as lower strng

        acctypes = ["collision with a fixed object",
                    "collision with vehicle",
                    "fall from or in moving vehicle",
                    "no collision and no object struck",
                    "other accident",
                    "struck pedestrian",
                    "struck animal",
                    "vehicle overturned (no collision)",
                    "collision with some other object"]
# all the accident types into a list
        date1 = self.text1.Value
        date2 = self.text2.Value
# date1 and 2 binded to input box

        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)
#  sellecting desired dates from the dataframe
        df1 = df.loc[mask]
        df1 = df1.groupby('ACCIDENT_TYPE')
# grouping by accident types

        count = 0
        while count != 1:
            inp = self.text3.Value
# binded to input box for the keywords
            sub = [string for string in acctypes if inp in string]
            if len(sub) == 1:
                va0 = sub[0]
                df10 = df1.get_group(va0)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            elif len(sub) == 2:
                va0 = sub[0]
                va1 = sub[1]
                df2 = df1.get_group(va0)
                df3 = df1.get_group(va1)
                frames = [df2, df3]
                df10 = pd.concat(frames)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            elif len(sub) == 3:
                va0 = sub[0]
                va1 = sub[1]
                va2 = sub[2]
                df2 = df1.get_group(va0)
                df3 = df1.get_group(va1)
                df4 = df1.get_group(va2)
                frames = [df2, df3,df4]
                df10 = pd.concat(frames)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            elif len(sub) == 4:
                va0 = sub[0]
                va1 = sub[1]
                va2 = sub[2]
                va3 = sub[3]
                df2 = df1.get_group(va0)
                df3 = df1.get_group(va1)
                df4 = df1.get_group(va2)
                df5 = df1.get_group(va3)
                frames = [df2, df3, df4,df5]
                df10 = pd.concat(frames)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            elif len(sub) == 5:
                va0 = sub[0]
                va1 = sub[1]
                va2 = sub[2]
                va3 = sub[3]
                va4 = sub[4]
                df2 = df1.get_group(va0)
                df3 = df1.get_group(va1)
                df4 = df1.get_group(va2)
                df5 = df1.get_group(va3)
                df6 = df1.get_group(va4)
                frames = [df2, df3, df4,df5,df6]
                df10 = pd.concat(frames)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            elif len(sub) == 6:
                va0 = sub[0]
                va1 = sub[1]
                va2 = sub[2]
                va3 = sub[3]
                va4 = sub[4]
                va5 = sub[5]
                df2 = df1.get_group(va0)
                df3 = df1.get_group(va1)
                df4 = df1.get_group(va2)
                df5 = df1.get_group(va3)
                df6 = df1.get_group(va4)
                df7 = df1.get_group(va5)
                frames = [df2, df3, df4, df5, df6, df7]
                df10 = pd.concat(frames)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            elif len(sub) == 7:
                va0 = sub[0]
                va1 = sub[1]
                va2 = sub[2]
                va3 = sub[3]
                va4 = sub[4]
                va5 = sub[5]
                va6 = sub[6]
                df2 = df1.get_group(va0)
                df3 = df1.get_group(va1)
                df4 = df1.get_group(va2)
                df5 = df1.get_group(va3)
                df6 = df1.get_group(va4)
                df7 = df1.get_group(va5)
                df8 = df1.get_group(va6)
                frames = [df2, df3, df4, df5, df6, df7,df8]
                df10 = pd.concat(frames)
                table = DataTable(df10)
                grid = wx.grid.Grid(self, -1)
                grid.SetTable(table, takeOwnership=True)
                grid.AutoSizeColumns()
                mainSizer = wx.BoxSizer(wx.VERTICAL)
                sizer = wx.BoxSizer(wx.HORIZONTAL)
                sizer.Add(grid, 0, wx.EXPAND)
                sizerbtns = wx.BoxSizer(wx.HORIZONTAL)
                mainSizer.Add(sizer, 0, wx.ALL, 5)
                mainSizer.Add(sizerbtns, 0, wx.CENTER)
                sizer.SetSizeHints(self)
                self.SetSizerAndFit(mainSizer)
                count += 1
            else:
                print("Invalid Word Try again")
# if function if the inputed word is in mutiple keyword and displaying the information
# displaying the filter data in selected dates

frame = index(None, "Car Accident")
app.MainLoop()
