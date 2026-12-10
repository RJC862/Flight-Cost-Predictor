# Train/Test/Validation split

The data will be split by search date. The training set will include search dates from March to July, and the validation set will be search dates from August to September.

This will be the best split for the purpose of the model, which is to predict a flight's price based on the current date and the departure date.

Note: observation dates in July may overlap through to August. I'll fix this by using an embargo rule and dropping the last seven days for each split.

I also want to have a generalization test. I'll start by holding MSP-ORD from training set. This is the best route to hold because it is the most unique in the whole sample. It doesn't go through LAX, is mostly nonstop, and very short.
Later on, I may repeat training, holding a different route each time. This will give me more information on how the heavily the model generalizes.
