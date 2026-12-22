data = [[1,2,"A"], [2,3,"A"], [3,4,"A"],
        [8,8,"B"], [9,9,"B"], [10,10,"B"]]

a = float(input("Enter first value: "))
b = float(input("Enter second value: "))

distances = sorted(
    [((x-a)**2 + (y-b)**2, c) for x,y,c in data]
)

nearest = [c for d,c in distances[:3]]
print("Predicted Class:", max(set(nearest), key=nearest.count))
