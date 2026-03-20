import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")
if device.type == "cuda":
    print(f"GPU: {torch.cuda.get_device_name(0)}")

# load the dataset, split into input (X) and output (y) variables

dataset = np.loadtxt('modeldata2.csv', delimiter=',')
X = np.concatenate((dataset[:,:7], dataset[:, 9:10]), axis=1)
y = dataset[:,7:9]

# normalize inputs and outputs for stable training
X_mean, X_std = X.mean(axis=0), X.std(axis=0)
y_mean, y_std = y.mean(axis=0), y.std(axis=0)
X = (X - X_mean) / X_std
y = (y - y_mean) / y_std

X = torch.tensor(X, dtype=torch.float32).to(device)
y = torch.tensor(y, dtype=torch.float32).to(device)

dataset_torch = torch.utils.data.TensorDataset(X, y)

# define the model
model = nn.Sequential(
    nn.Linear(8, 256),
    nn.BatchNorm1d(256),
    nn.ReLU(),
    nn.Linear(256, 256),
    nn.BatchNorm1d(256),
    nn.ReLU(),
    nn.Linear(256, 256),
    nn.BatchNorm1d(256),
    nn.ReLU(),
    nn.Linear(256, 2),
).to(device)
print(model)

# train the model
loss_fn   = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-5)
scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=2000, gamma=0.5)

n_epochs = 10000
model.train()

for epoch in range(n_epochs):
    y_pred = model(X)
    loss = loss_fn(y_pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    scheduler.step()
    if epoch % 500 == 0:
        print(f'Finished epoch {epoch}, loss {loss.item():.6f}, lr {optimizer.param_groups[0]["lr"]:.6f}')
    if loss.item() < 0.0001:
        print(f'Converged at epoch {epoch}, loss {loss.item():.6f}')
        break

# compute predictions and denormalize back to original scale
model.eval()
with torch.no_grad():
    y_pred = model(X)

y_pred_orig = y_pred.cpu().numpy() * y_std + y_mean
y_orig = y.cpu().numpy() * y_std + y_mean

print(f"Prediction (first 5):\n{y_pred_orig[:5]}")
print(f"Actual (first 5):\n{y_orig[:5]}")
torch.save(model, "model")