# Практика ML и Deep ML — приоритетный минимум

[Теория Classic ML у Шмидта](https://schmidtml.ru/ai/ml/classic.html) · [Практика Classic ML у Шмидта](https://schmidtml.ru/ai/practise/classic_ml.html) · [Теория Deep Learning у Шмидта](https://schmidtml.ru/ai/ml/dl.html) · [Практика Deep Learning у Шмидта](https://schmidtml.ru/ai/practise/dl.html) · [Roadmap DL](https://schmidtml.ru/ai/roadmap/dl.html) · [Каталог задач Deep-ML](https://www.deep-ml.com/problems)

✅ — выполнено. ⭐ **Обязательно** — минимум для NLP-собесов; *(необязательно)* — только если останется время после основного трека Шмидта и NeetCode 150.

Только то, что спрашивают на ML-coding раундах и что не закрыто обязательной практикой Шмидта. Решать после соответствующей темы в теории.

## Практика Classic ML

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Сложность | Комментарий |
| --- | --- | :---: | --- |
| [Логистическая регрессия — обучение](https://schmidtml.ru/ai/ml/classic.html#logistic_regression) | [№106 — обучение логистической регрессии градиентным спуском](https://www.deep-ml.com/problems/106) *(необязательно)* | 🔴 Сложная | Сигмоида, кросс-энтропия, градиент и шаг спуска руками на NumPy. У Шмидта логистическая регрессия только из sklearn. Заодно закрывает механику backprop для одного нейрона. |
| [Критерии ветвления](https://schmidtml.ru/ai/ml/classic.html#decision_tree_criteria) | [№138 — лучшее разбиение по Джини](https://www.deep-ml.com/problems/138) *(необязательно)* | 🟡 Средняя | Перебор признаков и порогов по минимуму взвешенной нечистоты Джини — основа деревьев, случайного леса и бустинга. У Шмидта деревья только из библиотек. **Если времени не хватает, пропустить первой.** |
| [KMeans](https://schmidtml.ru/ai/ml/classic.html#kmeans) | [№17 — алгоритм K-Means](https://www.deep-ml.com/problems/17) *(необязательно)* | 🟡 Средняя | Чередование назначения точек и пересчёта центроидов; классика ML-лайвкодинга. У Шмидта KMeans только из sklearn. Продумать случай пустого кластера. |
| [Практика Classic ML целиком](https://schmidtml.ru/ai/practise/classic_ml.html) | [Kaggle — Titanic: Machine Learning from Disaster](https://www.kaggle.com/competitions/titanic) *(необязательно)* | 🟢 Лёгкая | **Ноутбук вручную, без AI** (подсматривать можно только документацию sklearn/pandas). Бинарная классификация «выжил / не выжил»: EDA, пропуски, категориальные признаки, `Pipeline` + `ColumnTransformer`, кросс-валидация без утечек, бейзлайн → LogReg → дерево/бустинг, выбор метрики, выводы. Цель — уметь объяснить каждое решение. |

## Практика Deep ML

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Сложность | Комментарий |
| --- | --- | :---: | --- |
| [Обратное распространение ошибки](https://schmidtml.ru/ai/ml/dl.html#backpropagation) | ⭐ **Обязательно:** [№898 — Backprop a Linear Layer by Hand](https://www.deep-ml.com/problems/898) | 🟢 Лёгкая | Backprop без autograd: по `grad_output = dL/dy` получить `dW = xᵀ·grad_output`, `db = сумма по батчу`, `dx = grad_output·Wᵀ`. У Шмидта градиенты везде считает PyTorch. После решения устно (или на бумаге) расширить до двухслойной сети `Linear → ReLU → Linear`: тот же `linear_backward` дважды, между ними маска ReLU `(z > 0)`. Классический вопрос «выведи градиенты» на собеседовании. |
| [Batch Normalization](https://schmidtml.ru/ai/ml/dl.html#batchnorm) | [№115 — Batch Normalization for BCHW Input](https://www.deep-ml.com/problems/115) *(необязательно)* | 🟡 Средняя | Оси усреднения `(0, 2, 3)`, `gamma`/`beta`. У Шмидта только готовый `nn.BatchNorm2d`. В задаче нет `running_mean`/`running_var`, поэтому устно проговорить: разницу `train` и `eval`; отличие LayerNorm (среднее по признакам, не зависит от батча). |
| [Multi-Head Attention](https://schmidtml.ru/ai/ml/dl.html#multi-head-attention) | ⭐ **Обязательно:** [№94 — Implement Multi-Head Attention](https://www.deep-ml.com/problems/94) | 🔴 Сложная | Главная DL-задача для собеседований: `Q, K, V`, деление на $\sqrt{d_k}$, стабильный `softmax` (вычесть `max` до `exp`), разбиение на головы и конкатенация. **Не решать, если выполнены обе дополнительные задачи Шмидта** — [Self-Attention](https://schmidtml.ru/ai/practise/dl.html#dl-self-attention) и [Multi-Head](https://schmidtml.ru/ai/practise/dl.html#dl-multihead-attention): они полнее (маски, PyTorch). |
