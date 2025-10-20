import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots
from math import ceil
#Temp using stocks as products for testing purposes
#Product graphs will include mid and best bid/offer
#In temp code they will be +-1% off mid for ease
#Data contains 2y of past stock data from 04/10/2025
PRODUCTS = ["AAPL","GOOGL","NFLX","AMZN"]
df = pd.read_csv('testing_data.csv')
new_df = df
pnl = pd.Series(data=[0]*len(df["AAPL"]))
for product in PRODUCTS:
    new_df = pd.concat((new_df,(df[product]*0.99).to_frame(),(df[product]*1.01).to_frame()),ignore_index=True,axis=1)
new_df = pd.concat((new_df,pnl),axis=1,ignore_index=True)
df = new_df.drop(0,axis=1)
print(new_df.head(5))
df.columns = PRODUCTS + [product + x for product in PRODUCTS for x in ["_bid","_offer"]] +["pnl"]
positions_df = pd.DataFrame(columns=PRODUCTS)
print(positions_df.head(3))
print(df.head(5))

class Visualiser:
    def __init__(self,dataframe=None,log_file=None):
        self.df = dataframe
        self.log_file = log_file
        if self.df is None and self.log_file is None or self.df is not None and self.log_file is not None :
            raise Exception("You must provide either a dataframe or a log file, not both")

    def __create_graphs(self):
        subplot_titles = ("Pnl", "Positions",*PRODUCTS)
        fig = make_subplots(ceil(len(PRODUCTS)/2)+1,2,subplot_titles=subplot_titles)
        pnl_plot = px.line(self.df,x=self.df.index,y="pnl",
                           labels={"x":"Timestamp","y":"Pnl","index":"Timestamp","value":"price"})
        for trace in pnl_plot.data:
            fig.add_trace(trace,col=1,row=1)
        pos_plot = px.line(self.df,x=self.df.index,
                           labels={"x":"Timestamp","y":"Position","index":"Timestamp","value":"price"})
        pos_plot.add_hline(y=0,line_color="black",line_dash="solid")
        for trace in pos_plot.data:
            fig.add_trace(trace,row=1,col=2)
        prod_idx = 0
        for i in range(0,len(PRODUCTS)//2):
            for j in range(2):
                graph_labels = [PRODUCTS[prod_idx],PRODUCTS[prod_idx]+"_bid",PRODUCTS[prod_idx]+"_offer"]
                prod_plot = px.line(self.df,x=self.df.index,y=graph_labels,
                                    labels={"x":"Timestamp","y":"Price","index":"Timestamp","value":"price"})
                for trace in prod_plot.data:
                    fig.add_trace(trace,row=i+2,col=j+1)
                    print(PRODUCTS[prod_idx])
                prod_idx += 1
        return fig

    def display_visualisation(self):
        fig = self.__create_graphs()
        fig.show()

if __name__ == "__main__":
    vis = Visualiser(df)
    vis.display_visualisation()
