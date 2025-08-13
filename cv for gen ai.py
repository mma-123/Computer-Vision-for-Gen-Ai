#!/usr/bin/env python
# coding: utf-8

# In[29]:


import numpy as np 


# In[30]:


ones_arr = np.ones((5,5))


# In[31]:


ones_arr


# In[32]:


ones_arr = np.ones((5,5), dtype=int)


# In[33]:


ones_arr


# In[34]:


zeros_arr = np.zeros((3,3), dtype=int)
zeros_arr


# In[35]:


ones_arr


# In[36]:


ones_arr * 255 # converting the arrays into 255


# In[37]:


zeros_arr 


# In[38]:


ones_arr


# In[39]:


import matplotlib.pyplot as plt


# In[40]:


# all the graph/images keep inside the graph


# In[41]:


get_ipython().run_line_magic('matplotlib', 'inline')


# In[42]:


from PIL import Image # python image library


# In[43]:


sunset = Image.open('C://Users//smak_//Downloads/downtownsunset.jpeg')


# In[44]:


sunset


# In[45]:


#now we check the array format of the above images


# In[46]:


type(sunset)


# In[47]:


sunset_arr = np.asarray(sunset)
print(sunset_arr)


# In[48]:


type(sunset_arr)


# In[49]:


sunset_arr.shape


# In[57]:


plt.imshow(sunset_arr)
plt.show()


# In[51]:


sunset_red = sunset_arr.copy()


# In[59]:


sunset_red
plt.show()


# In[60]:


print(sunset_arr == sunset_red)


# In[62]:


plt.imshow(sunset_red)
plt.show()


# In[55]:


sunset_red.shape


# In[63]:


plt.imshow(sunset_red[:,:,0])
plt.show()


# In[65]:


print(sunset_red[:,:,0])


# In[66]:


plt.imshow(sunset_red[:,:,0], cmap='gray')
plt.show()


# In[68]:


plt.imshow(sunset_red[:,:,0], cmap='Blues')
plt.show()


# In[71]:


plt.imshow(sunset_red[:,:,0], cmap='PuBu')
plt.show()


# In[72]:


plt.imshow(sunset_red[:,:,0], cmap='Greys')
plt.show()


# In[73]:


#https://matplotlib.org/stable/gallery/color/colormap_reference.html


# In[74]:


plt.imshow(sunset_red[:,:,1], cmap='Greys')
plt.show()


# In[75]:


plt.imshow(sunset_red[:,:,0], cmap='grey')
plt.show()


# In[78]:


plt.imshow(sunset_red[:,:,2], cmap='Greys')
plt.show()


# In[83]:


sunset_red[:,:,0]


# In[84]:


sunset_red[:,:,1]


# In[85]:


sunset_red[:,:,2]


# In[86]:


sunset_red[:,:,0] = 0


# In[87]:


sunset_red[:,:,0]


# In[90]:


plt.imshow(sunset_red)
plt.show()


# In[91]:


sunset_red[:,:,2] = 0


# In[92]:


sunset_red[:,:,2]


# In[93]:


plt.imshow(sunset_red)
plt.show()


# In[94]:


sunset_arr


# In[95]:


sunset_red


# In[99]:


sunset


# In[101]:


arr1 = np.asarray(sunset)
arr1


# In[102]:


type(arr1)


# In[103]:


arr1.shape


# In[105]:


plt.imshow(arr1)
plt.show()


# In[106]:


sunset_img1 = arr1.copy()


# In[108]:


sunset_img1[:,:,0] = 0


# In[112]:


plt.imshow(sunset_img1)
plt.show()


# In[113]:


sunset_img1[:,:,1]


# In[114]:


sunset_img1[:,:,1] = 0


# In[116]:


plt.imshow(sunset_img1) 
plt.show()


# In[ ]:




