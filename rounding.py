'''
Author: Chris
Date: 21/08/25
Description: program for rounding
Version: 1.0
'''
#------libraries--------------



#------functions-------------



#------main------------------
if __name__ == '__main__':
    total = ((10.2823+7.6991)/2.66)
    print(total)
    totalrounded = round(total, 2)
    print(totalrounded)
    
    #alternative way, slicing
    print(f'This is the total {total:.2f} ', total)