import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

print(torch.cuda.device_count())

# load the dataset, split into input (X) and output (y) variables

dataset = np.loadtxt('modeldata2.csv', delimiter=',')
X = np.concatenate((dataset[:,:7], dataset[:, 9:10]), axis=1)
y = dataset[:,7:9]


X = torch.tensor(X, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.float32)

# define the model
model = nn.Sequential(
    nn.Linear(8, 80),
    nn.Sigmoid(),
    nn.Linear(80, 80),
    nn.Sigmoid(),
    nn.Linear(80, 80),
    nn.Sigmoid(),
    nn.Linear(80, 80),
    nn.Sigmoid(),
    nn.Linear(80, 2),
)
print(model)

# train the model
loss_fn   = nn.MSELoss()  # Mean Squared Error
optimizer = optim.Adam(model.parameters(), lr=0.10)
#scheduler = optim.lr_scheduler.ExponentialLR(optimizer, .9965)

n_epochs = 25000
batch_size = 128
model.train()

for epoch in range(n_epochs):
    for i in range(0, len(X), batch_size):
        Xbatch = X[i:i+batch_size]
        y_pred = model(Xbatch)
        ybatch = y[i:i+batch_size]
        loss = loss_fn(y_pred, ybatch)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    print(f'Finished epoch {epoch}, latest loss {loss}')
    #scheduler.step()
    if(loss < 1000):
        break

# compute accuracy (no_grad is optional)
with torch.no_grad():
    y_pred = model(X)
accuracy = (y_pred.round() == y).float().mean()
print(f"Prediction {y_pred}")
print(f"Actual: {y}")
torch.save(model, "model")