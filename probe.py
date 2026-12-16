# PyTorch: Build a Complete Training Loop

import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F


def train_model(model, X_train, y_train, X_val, y_val, epochs, batch_size, lr):
    """
    Train a PyTorch model and return training history.

    This is the standard PyTorch training pattern you'll use everywhere.
    Now you can use torch.optim to handle the gradient updates!

    Args:
        model: nn.Module to train
        X_train: training features, shape (N, ...)
        y_train: training labels, shape (N,)
        X_val: validation features, shape (M, ...)
        y_val: validation labels, shape (M,)
        epochs: number of training epochs
        batch_size: mini-batch size
        lr: learning rate

    Returns:
        history: List of dicts, one per epoch, with keys:
            - 'epoch': epoch number (starting from 1)
            - 'train_loss': average training loss for the epoch
            - 'val_loss': validation loss after the epoch
            - 'val_accuracy': validation accuracy after the epoch

    Steps:
        1. Create optimizer: optim.Adam(model.parameters(), lr=lr)
        2. Create loss function: nn.CrossEntropyLoss()
        3. For each epoch:
            a. Shuffle training data
            b. Loop over mini-batches:
                - optimizer.zero_grad()
                - Forward pass
                - Compute loss
                - loss.backward()
                - optimizer.step()
            c. Compute validation accuracy
            d. Append metrics to history
        4. Return history

    Hints:
        - torch.randperm(n) gives a random permutation for shuffling
        - Use model.train() before training, model.eval() before validation
        - Use torch.no_grad() during validation
        - logits.argmax(dim=1) gives predicted classes
    """
    # TODO: Implement the training loop

    history = []

    # Your code here
    optimizer = optim.Adam(model.parameters(), lr=lr)
    criterion = nn.CrossEntropyLoss()
    for epoch in range(epochs):
        model.train()
        perm = torch.randperm(len(X_train))
        total_loss, num_batches = 0.0, 0
        for start in range(0, len(X_train), batch_size):
            batch_idx = perm[start:start + batch_size]
            X_batch = X_train[batch_idx]
            y_batch = y_train[batch_idx]
            optimizer.zero_grad()
            outputs = model(X_batch) #Forward pass
            loss = criterion(outputs, y_batch) #Compute loss
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
            num_batches += 1

        model.eval()
        with torch.no_grad():
          val_logits = model(X_val)
          val_loss = criterion(val_logits, y_val).item()
          preds = val_logits.argmax(dim=1)
          val_accuracy = (preds == y_val).float().mean().item()

        history.append({

            'epoch': epoch + 1,
            'train_loss': total_loss / num_batches,
            'val_loss': val_loss,
            'val_accuracy': val_accuracy,
        })

    return history



model = nn.Linear(10, 2)
X_train = torch.randn(100, 10)
y_train = torch.randint(0, 2, (100,))
X_val = torch.randn(20, 10)
y_val = torch.randint(0, 2, (20,))
history = train_model(model, X_train, y_train, X_val, y_val, epochs=2, batch_size=16, lr=0.01)
print(isinstance(history, list) and len(history) == 2)

# Expected Output:
# True
