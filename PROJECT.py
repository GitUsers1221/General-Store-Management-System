# -*- coding: utf-8 -*-
"""
Created on Tue Jan 25 18:56:18 2022

@author: piyush
"""

import mysql.connector
import datetime
now = datetime.datetime.now()

#inventory   
def inv_mgmt( ):
           while True :
                      print("\t\t\t 1. List Product")       
                      print("\t\t\t 2. Add New Product")
                      print("\t\t\t 3. Delete Product")
                      print("\t\t\t 4. Update Quantity Of Product") # REQUIRES ATTENTION
                      print("\t\t\t 5. Back (Main Menu)")
                      p=int (input("\t\tEnter Your Choice :"))
                      if p==2:
                                 add_item()
                      if p==1:
                                 search_item()
                      if p==4:
                                 update_item()
                      if p==3:
                                 delete_item()
                      if p== 5 :
                                 break

def purchase_mgmt( ):
           while True :
                      print("\t\t\t 1. List Purchase")
                      print("\t\t\t 2. Add Purchase")
                      print("\t\t\t 3. Delete Purchase")
                      print("\t\t\t 4. Back (Main Menu)")
                      o=int (input("\t\tEnter Your Choice :"))
                      if o==2 :
                                 add_purchase()
                      if o==1 :
                                 list_purchase()
                      if o== 4 :
                                 break
                      if o== 3:
                                 delete_purchase()
                          
                             

def sales_mgmt( ):
           while True :
                      print("\t\t\t 1. List Sales")
                      print("\t\t\t 2. Add Sales")
                      print("\t\t\t 3. Delete Sales")
                      print("\t\t\t 4. Back (Main Menu)")
                      s=int (input("\t\tEnter Your Choice :"))

                      if s== 1 :
                                 list_sale()
                      if s== 3 :
                                 delete_sale()
                      if s== 2 :
                                 add_sales()
                      if s== 4 :
                                 break
                          
def add_purchase():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           now = datetime.datetime.now()
           sql="INSERT INTO purchase(INVOICE_NO,DATE,FID,FIRM_NAME,ITEM,ITEM_CODE,CATEGORY,QUANTITY,AMOUNT,TOTAL_AMOUNT) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
           Invoice_No=now.year+(now.month*100)+now.day+now.hour+now.minute
           Date=input("Enter Date: ")
           FID=int(input("Enter Firm ID: "))
           sql1="select * from firm where fid=%s"
           value1=(FID,)
           mycursor.execute(sql1,value1)
           for i in mycursor:
               fname=i[1]
           ItemCode=int(input("Enter item code: "))
           sql2="SELECT * FROM INVENTORY WHERE ITEM_CODE=%s"
           value2=(ItemCode,)
           mycursor.execute(sql2,value2)
           for i in mycursor:
               Item=i[1]
               cat=i[3]
           qty=int(input("Enter product quantity : "))
           amount=float(input("Enter Product unit price: "))
           total=qty*amount
           val=(Invoice_No,Date,FID,fname,Item,ItemCode,cat,qty,amount,total)
           mycursor.execute(sql,val)
           mydb.commit()

def list_purchase():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="SELECT * from purchase"
           mycursor.execute(sql)
           
           print("\t\t\t\t\t\t\t\t PURCHASE DETAILS")
           print("-"*140)
           
           print("INVOICE_NO    DATE	  FID	        FIRM_NAME	  ITEM	          ITEM_CODE	   CATEGORY	QUANTITY      AMOUNT    TOTAL_AMOUNT")
           print("-"*140)
           for x in mycursor:
               
                      print('  ',x[0],'   ',x[1],' ',x[2],' ',x[3],'     \t',x[4],'\t     ',x[5],' \t',x[6],'\t ',x[7],'    \t',x[8],'\t    ',x[9])
           print("-"*140)
           
                
def delete_purchase():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           inv=int(input("Enter the Invoice No :"))
           sql=("DELETE FROM purchase WHERE invoice_no = %s")
           value1=(inv,)
           sql0=("Select item_code FROM purchase WHERE invoice_no = %s")
           value=(inv,)
           mycursor.execute(sql0,value)
           for i in mycursor:
               pass
           pcode=i[0]
           sql1=("select quantity from inventory where item_code = %s")
           val=(pcode,)
           mycursor.execute(sql1,val)
           for inv in mycursor:
               pass 
           sql2=("select sum(quantity) from sales where item_code = %s")
           val=(pcode,)
           mycursor.execute(sql2,val)
           for sa in mycursor:
               pass
           sql3=("select sum(quantity) from purchase where item_code = %s")
           val=(pcode,)
           mycursor.execute(sql3,val)
           for pu in mycursor:
               pass
           sql5=("select quantity from purchase where invoice_no =%s ")
           mycursor.execute(sql5,value)
           for qty in mycursor:
               pass
           if pu[0]==None:
               print("ALERT! PURCHASE TRANACTION NOT FOUND!")
           elif sa[0]==None:
                dif= pu[0]-qty[0]
           else:
                dif= pu[0]-sa[0]-qty[0]
                sql4=("update inventory set quantity = %s where item_code= %s")
                val=(dif,pcode,)
                if dif>=0:   
                    mycursor.execute(sql,value1)
                    mydb.commit()
                    print(mycursor.rowcount,"record(s) deleted")
                    mycursor.execute(sql4,val)
                    mydb.commit()
                else:
                    print("RECORD CANNOT BE DELETED!")
     
           
def add_item():
    # adds into inventory
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="INSERT INTO inventory(Item_Code,item,Quantity,category) values (%s,%s,%s,%s)"
           code=int(input("\t\tEnter item code :"))
           search="SELECT count(*) FROM inventory WHERE Item_Code=%s;"
           val=(code,)
           mycursor.execute(search,val)
           for x in mycursor:
                      cnt=x[0]
           if cnt==0:
                      name=input("\t\tEnter product name :")
                      qty=0
                      cat=input("\t\tEnter Product category :")
                      val=(code,name,qty,cat)
                      mycursor.execute(sql,val)
                      mydb.commit()
           else:
                      print("\t\t Product already exist")
def update_item():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           code=int(input("Enter Itemcode: "))
           sql1=("select quantity from inventory where item_code = %s")
           val=(code,)
           mycursor.execute(sql1,val)
           for inv in mycursor:
               pass 
           sql2=("select sum(quantity) from sales where item_code = %s")
           val=(code,)
           mycursor.execute(sql2,val)
           for sa in mycursor:
               pass
           sql3=("select sum(quantity) from purchase where item_code = %s")
           val=(code,)
           mycursor.execute(sql3,val)
           for pu in mycursor:
               pass
           if pu[0]==None:
               print("ALERT! NO PURCHASE TRANACTION HAS BEEN FOUND!")
           elif sa[0]==None:
               print("ALERT! NO SALES TRANACTION HAS BEEN FOUND!")   
           else:
               dif=pu[0]-sa[0]
           #print(dif)
               sql=("update inventory set quantity = %s where item_code= %s")
               val=(dif,code,)
               mycursor.execute(sql,val)
               if dif>0:    
                   mydb.commit()
               print("QUANTITY UPDATED SUCESSFULLY!")
         
def delete_item():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           code=int(input("Enter the item code :"))
           sql=("DELETE FROM inventory WHERE item_code = %s;")          
           val=(code,)
           mycursor.execute(sql,val)
           print("RELATED TRANSACTIONS DELETED! ")

def search_item():
                    
           while True :
                      print("\t\t\t 1. List all product")
                      print("\t\t\t 2. List product code wise")
                      print("\t\t\t 3. List product categoty wise")
                      print("\t\t\t 4. Back (Main Menu)")
                      s=int (input("\t\tEnter Your Choice :"))
                      if s==1 :
                                 list_item()
                      if s==2 :
                                  code=int(input(" Enter product code :"))
                                  list_prcode(code)
                                  
                      if s==3 :
                                  cat=input("Enter category :")
                                  list_prcat(cat)
                                 
                      if s== 4 :
                                 break
def list_item():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="SELECT * from inventory"
           mycursor.execute(sql)
           print("\t\t\t\t INVENTORY DETAILS")
           print("\t\t","-"*60)
           print("\t\t ITEMCODE    ITEM              QUANTITY       CATEGORY")
           print("\t\t","-"*60)
           for i in mycursor:
                      print("\t\t  ",i[0],"\t   ",i[1],"     \t ",i[2],"\t     ",i[3])
           print("\t\t","-"*60)

def list_prcode(code):
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="SELECT * from inventory WHERE Item_Code=%s"
           val=(code,)
           mycursor.execute(sql,val)
           print("\t\t\t\t PRODUCT DETAILS")
           print("\t\t","-"*60)
           print("\t\t ITEMCODE    ITEM              QUANTITY       CATEGORY")
           print("\t\t","-"*60)
           for i in mycursor:
                      print("\t\t  ",i[0],"\t   ",i[1],"     \t ",i[2],"\t     ",i[3])
           print("\t\t","-"*60)
def list_prcat(cat):
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           print (cat)
           sql="SELECT * from inventory WHERE Category =%s"
           val=(cat,)
           mycursor.execute(sql,val)
           print("\t\t\t\t PRODUCT DETAILS")
           print("\t\t","-"*60)
           print("\t\t ITEMCODE    ITEM              QUANTITY       CATEGORY")
           print("\t\t","-"*60)
           for i in mycursor:
                      print("\t\t  ",i[0],"\t   ",i[1],"     \t ",i[2],"\t     ",i[3])
           print("\t\t","-"*60)



def list_sale():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="SELECT * FROM sales"
           mycursor.execute(sql)
           print(" \t\t\t\t\t\t\t\tSALES DETAILS")
           print("-"*140)
           print("INVOICE_NO    DATE	  FID	        FIRM_NAME	  ITEM	      ITEM_CODE	  CATEGORY	QUANTITY   AMOUNT    TOTAL_AMOUNT")
           print("-"*140)
           for x in mycursor:
                      print('  ',x[0],'   ',x[1],' ',x[2],' ',x[3],' \t',x[4],'\t ',x[5],'\t ',x[6],' \t',x[7],'  \t ',x[8],'  \t',x[9])
                      
           print("-"*140)
                                 
def delete_sale():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           inv=int(input("Enter the Invoice No. :"))
           sql=("DELETE FROM sales WHERE invoice_no = %s")
           value1=(inv,)
           sql0=("Select item_code FROM sales WHERE invoice_no = %s")
           value=(inv,)
           mycursor.execute(sql0,value)
           for i in mycursor:
               pass
           pcode=i[0]
           sql1=("select quantity from inventory where item_code = %s")
           val=(pcode,)
           mycursor.execute(sql1,val)
           for inv in mycursor:
               pass 
           sql2=("select sum(quantity) from sales where item_code = %s")
           val=(pcode,)
           mycursor.execute(sql2,val)
           for sa in mycursor:
               pass
           sql3=("select sum(quantity) from purchase where item_code = %s")
           val=(pcode,)
           mycursor.execute(sql3,val)
           for pu in mycursor:
               pass
           sql5=("select quantity from sales where invoice_no =%s ")
           mycursor.execute(sql5,value)
           for qty in mycursor:
               pass
           if sa[0]==None:
               print("ALERT! SALES TRANACTION NOT FOUND!")
           else:           
               dif=pu[0]-sa[0]+qty[0]
               sql4=("update inventory set quantity = %s where item_code= %s")
               val=(dif,pcode,)
               mycursor.execute(sql4,val)
               mydb.commit()
               if dif>0:    
                   mycursor.execute(sql,value1)
                   mydb.commit()
                   print(mycursor.rowcount,"record(s) deleted")      

def add_sales():
            
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           now = datetime.datetime.now()
           sql="INSERT INTO sales(INVOICE_NO,DATE,FID,FIRM_NAME,ITEM,ITEM_CODE,CATEGORY,QUANTITY,AMOUNT,TOTAL_AMOUNT) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
           Invoice_No=now.year+(now.month*100)+now.day+now.hour+now.minute
           Date=input("Enter Date: ")
           FID=int(input("Enter Firm ID: "))
           sql1="select * from firm where fid=%s"
           value1=(FID,)
           mycursor.execute(sql1,value1)
           for i in mycursor:
               fname=i[1]
           ItemCode=int(input("Enter item code: "))
           sql2="SELECT * FROM INVENTORY WHERE ITEM_CODE=%s"
           value2=(ItemCode,)
           mycursor.execute(sql2,value2)
           for i in mycursor:
               Item=i[1]
               cat=i[3]
           qty=int(input("Enter product quantity : "))
           amount=float(input("Enter Product unit price: "))
           total=qty*amount
           val=(Invoice_No,Date,FID,fname,Item,ItemCode,cat,qty,amount,total)
           mycursor.execute(sql,val)
           mydb.commit()
           sql1=("select sum(quantity) from purchase where item_code = %s")
           val=(ItemCode,)
           mycursor.execute(sql1,val)
           for pu in mycursor:    
               pass
           sql2=("select sum(quantity) from sales where item_code = %s")
           val=(ItemCode,)
           mycursor.execute(sql2,val)
           for sa in mycursor:
               pass
           if sa[0]==None:
               print("A NEW TRANSACTION IS ADDED TO SALES")   
           elif sa[0] <= pu[0]:
               print("A NEW TRANSACTION IS ADDED TO SALES")
           else:
               sql=("update sales set quantity = %s ,total_amount = %s where invoice_no= %s")
               quantity=int(input("Enter smaller quantity: "))
               total1=quantity*amount
               val=(quantity,total1,Invoice_No)
               mycursor.execute(sql,val)
               mydb.commit()
               
def firm_mgmt():
           while True :
                      print("\t\t\t 1. List Firm")
                      print("\t\t\t 2. Add Firm")
                      print("\t\t\t 3. Delete Firm")
                      print("\t\t\t 4. Back (Main Menu)")
                      o=int (input("\t\tEnter Your Choice :"))
                      if o==2 :
                                 add_firm()
                      if o==1 :
                                 list_firm()
                      if o== 4 :
                                 break
                      if o== 3:
                                 delete_firm()
def add_firm():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="INSERT INTO FIRM(FID,FIRM_NAME) values (%s,%s)"
           FID=int(input("Enter Firm ID: "))
           FNAME=input("Enter FIRM NAME: ")           
           val=(FID,FNAME)
           mycursor.execute(sql,val)
           mydb.commit()
           
def delete_firm():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           FID=int(input("Enter FIRM ID :"))
           sql="DELETE FROM FIRM WHERE FID = %s;"
           val=(FID,)
           mycursor.execute(sql,val)
           mydb.commit()
           print(mycursor.rowcount," record(s) deleted")  
           
def list_firm():
           mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
           mycursor=mydb.cursor()
           sql="SELECT * FROM firm"
           mycursor.execute(sql)
           print(" \t\t\t\tSALES DETAILS")
           print("-"*30)
           print(" FID          FIRM NAME")
           print("-"*30)
           for x in mycursor:
                      print(x[0],"\t  ",x[1])
           print("-"*30)
           
# ON BASIS OF ITEM CODE
def pl_code():    
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
    mycursor=mydb.cursor()
    itemcode=int(input("Enter ItemCode:"))
    sql="select sum(total_amount) from purchase where item_code = %s"
    val=(itemcode,)
    mycursor.execute(sql,val)
    for i in mycursor:
        pi=i[0]
    sql="select sum(total_amount) from sales where item_code = %s"
    mycursor.execute(sql,val)
    for i in mycursor:
        po=i[0]

    if ((pi-po)>0):
        print('LOSS BY', pi-po)
    else:
        print('PROFIT BY', (pi-po)*-1)
            

# ON BASIS OF CATEGORY
def pl_cat():
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
    mycursor=mydb.cursor()
    cat=input("Enter Category: ")
    sql="select sum(total_amount) from purchase where Category = %s"
    val=(cat,)
    mycursor.execute(sql,val)
    for i in mycursor:
        pi=i[0]
    sql="select sum(total_amount) from sales where Category = %s"
    mycursor.execute(sql,val)
    for i in mycursor:
        po=i[0]

    if ((pi-po)>0):
        print('LOSS BY', pi-po)
    else:
        print('PROFIT BY', (pi-po)*-1)  
        
def pl_total():    
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="class",database="shop")
    mycursor=mydb.cursor()
    sql="select sum(total_amount) from purchase "
    mycursor.execute(sql,)
    for i in mycursor:
        pi=i[0]
    sql="select sum(total_amount) from sales "
    mycursor.execute(sql,)
    for i in mycursor:
        po=i[0]

    if ((pi-po)>0):
        print('LOSS BY', pi-po)
    else:
        print('PROFIT BY', (pi-po)*-1)
        
def EARNINGS():
    while True:
        print("1. Net Earning")
        print("2. Code Based")
        print("3. Category Based")
        print("4. EXIT\n")
        n=int(input("Enter your choice :"))
        if n== 2:
                  pl_code()
        if n== 3:
                  pl_cat()
        if n== 1:
                  pl_total()
        if n== 4:
            break


while True:
       
           print("\t\t\t    SHOP")
           print("\t\t\t ****************\n")
           print("\t\t 1. PRODUCT MANAGEMENT(INVENTORY)\n")
           print("\t\t 2. FIRM DETAILS\n")
           print("\t\t 3. SALES MANAGEMENT\n")
           print("\t\t 4. PURCHASE MANAGEMENT\n")
           print("\t\t 5. EARNINGS\n")
           print("\t\t 6. EXIT\n")
           n=int(input("Enter your choice :"))
           if n== 1:    
                      inv_mgmt()
           if n== 4:
                      purchase_mgmt()
           if n== 3:
                      sales_mgmt()
           if n== 2:
                      firm_mgmt()
           if n== 6:
                      break
           if n== 5:
                      EARNINGS()