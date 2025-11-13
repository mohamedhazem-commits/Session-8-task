import matplotlib.pyplot as plt
x = [ "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat" ]
y = [ 23, 24, 26, 28, 29 , 24, 24 ]
plt.plot(x, y, marker='.', linestyle='-', color='gold')
plt.title("Weather weekly temperature variation")
plt.xlabel("Days of the week")
plt.ylabel(" Temperature in degrees Celsius")
print(plt.show())