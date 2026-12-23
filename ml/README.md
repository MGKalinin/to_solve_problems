# Практика ML и Deep ML — приоритетный минимум

[Теория Classic ML у Шмидта](https://schmidtml.ru/ai/ml/classic.html) · [Практика Classic ML у Шмидта](https://schmidtml.ru/ai/practise/classic_ml.html) · [Теория Deep Learning у Шмидта](https://schmidtml.ru/ai/ml/dl.html) · [Roadmap DL](https://schmidtml.ru/ai/roadmap/dl.html) · [Каталог задач Deep-ML](https://www.deep-ml.com/problems)

✅ — выполнено.

Только ключевые задачи для ML-coding раундов на собеседованиях (решать точечно после прохождения соответствующей темы в теории).

## Практика Classic ML

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка)                                                                | Комментарий |
| --- |-----------------------------------------------------------------------------------------------------| --- |
| [Метрики классификации — бинарный F1](https://schmidtml.ru/ai/ml/classic.html#classification_metrics) | [№91 — F1](https://www.deep-ml.com/problems/91) ✅ Закрыта                                           | Выполнено. Проверка влияния FP и FN на F1 и случая без положительных предсказаний. |
| [Вероятность классификации — ROC AUC](https://schmidtml.ru/ai/ml/classic.html#probability_clf) | [№277 — ROC AUC](https://www.deep-ml.com/problems/277)                                              | Расчёт площади под ROC-кривой по скорам модели и обработка одинаковых скоров. |
| [Логистическая регрессия — обучение](https://schmidtml.ru/ai/ml/classic.html#logistic_regression) | [№106 — обучение логистической регрессии градиентным спуском](https://www.deep-ml.com/problems/106) | Связка сигмоиды, кросс-энтропии и шага градиентного спуска в одном коде. |
| [Критерии ветвления](https://schmidtml.ru/ai/ml/classic.html#decision_tree_criteria) | [№138 — лучшее разбиение по Джини](https://www.deep-ml.com/problems/138)                            | Перебор признаков и порогов по снижению взвешенной нечистоты Джини. |
| [KMeans](https://schmidtml.ru/ai/ml/classic.html#kmeans) | [№17 — алгоритм K-Means](https://www.deep-ml.com/problems/17)                                       | Чередование назначения точек и пересчёта центроидов; классика ML-лайвкодинга. |
| [PCA](https://schmidtml.ru/ai/ml/classic.html#pca) | [№19 — метод главных компонент](https://www.deep-ml.com/problems/19)                                | Центрирование, ковариационная матрица, собственные векторы и проекция. |

## Практика Deep ML

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка)                                                                                          | Комментарий |
| --- |-------------------------------------------------------------------------------------------------------------------------------| --- |
| [Функции активации — Softmax](https://schmidtml.ru/ai/ml/dl.html#activation-functions) | [№23 — Softmax Activation Function](https://www.deep-ml.com/problems/23)                                                      | Численная стабильность (вычитание `max(x)` до `exp`) — частая ловушка на лайвкодинге. |
| [Прямой и обратный проход](https://schmidtml.ru/ai/ml/dl.html#forward_backward) | [Lab №13 — PyTorch: Build a Complete Training Loop](https://www.deep-ml.com/labs/13) <br>✅ 16.12.2026<br>повторить 18.12.2026 | **При повторе обратить внимание:** 1) `torch.randperm(len(X_train))` принимает длину, а не тензор; 2) обнулить `total_loss, num_batches = 0.0, 0` до цикла по батчам и копить `loss.item()`; 3) `for start in range(0, len(X_train), batch_size)` и вырезать `perm[start:start+batch_size]`; 4) не забыть `loss.backward()` перед `optimizer.step()`; 5) валидация строго внутри `model.eval()` + `with torch.no_grad():` (`argmax(dim=1)` → `.float().mean().item()`) и `'epoch': epoch + 1`. |
| [Backpropagation](https://schmidtml.ru/ai/ml/dl.html#backpropagation) | [№25 — Single Neuron with Backpropagation](https://www.deep-ml.com/problems/25)                                               | Forward, MSE, chain rule и обновление весов руками — закрепляет механику обучения. |
| [Adam](https://schmidtml.ru/ai/ml/dl.html#adam) | [№49 — Implement Adam Optimization Algorithm](https://www.deep-ml.com/problems/49)                                            | Первый и второй моменты (`m`, `v`) плюс bias correction на первых шагах. |
| [DropOut](https://schmidtml.ru/ai/ml/dl.html#dropout) | [№901 — Implement Dropout from Scratch](https://www.deep-ml.com/problems/901)   <br>✅ 24.12.2026<br>повторить 26.12.2026                                          | Inverted dropout: обнуление с вероятностью `p`, масштабирование на `1 / (1 - p)` в `train` и пропуск без изменений в `eval`. |
| [Batch Normalization](https://schmidtml.ru/ai/ml/dl.html#batchnorm) | [№115 — Batch Normalization for BCHW Input](https://www.deep-ml.com/problems/115)                                             | Оси усреднения, `running_mean`/`running_var` и разница между `train` и `eval`. |
| [Self-Attention](https://schmidtml.ru/ai/ml/dl.html#self-attention) | [№53 — Implement Self-Attention Mechanism](https://www.deep-ml.com/problems/53)                                               | Мастхэв на DL-собесах: `Q, K, V`, деление на $\sqrt{d_k}$, `softmax` и умножение на `V`. |
| [Multi-Head Attention](https://schmidtml.ru/ai/ml/dl.html#multi-head-attention) | [№94 — Implement Multi-Head Attention](https://www.deep-ml.com/problems/94)                                                   | Проекции, разбиение на головы (`reshape`/`transpose`), параллельный attention и конкатенация. |
| [Layer Normalization](https://schmidtml.ru/ai/ml/dl.html#layer-norm) | [№109 — Implement Layer Normalization for Sequence Data](https://www.deep-ml.com/problems/109)                                | Нормализация по оси признаков для 3D-тензора `(B, T, D)` с обучаемыми `gamma`/`beta` — база трансформеров. |
