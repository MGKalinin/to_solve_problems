# Практика классического ML

[Теория Classic ML у Шмидта](https://schmidtml.ru/ai/ml/classic.html) · [Практика Classic ML у Шмидта](https://schmidtml.ru/ai/practise/classic_ml.html) · [Каталог задач Deep-ML](https://www.deep-ml.com/problems)

🟢 — выполнено.

## Блок 1. Постановка задачи машинного обучения

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Обучение с учителем](https://schmidtml.ru/ai/ml/classic.html#supervised_learning) | [№847 — базовый классификатор](https://www.deep-ml.com/problems/847) · Medium | Построй базовый прогноз по меткам обучающей выборки. Проверь, как частота классов влияет на прогноз по самому частому классу. |
| [Выборки](https://schmidtml.ru/ai/ml/classic.html#samples) | [№1058 — случайное разбиение на train, validation и test](https://www.deep-ml.com/problems/1058) · Easy | Проверь размеры частей и отсутствие пересечений по индексам. Разбери роль каждой выборки в эксперименте. |
| [Типы задач](https://schmidtml.ru/ai/ml/classic.html#ml_definition) — [классификация](https://schmidtml.ru/ai/ml/classic.html#classification_definition) | [№104 — бинарная классификация логистической моделью](https://www.deep-ml.com/problems/104) · Easy | Получи метки из вероятностей по порогу. Проверь, к какому классу относится значение ровно на пороге. |
| [Регрессия](https://schmidtml.ru/ai/ml/classic.html#regression_definition) | [№15 — линейная регрессия градиентным спуском](https://www.deep-ml.com/problems/15) · Easy | Подбери веса для числового таргета. Проследи, как предсказание меняется вместе с признаками и свободным членом. |

## Блок 2. Функции потерь

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Функция потерь и эмпирический риск](https://schmidtml.ru/ai/ml/classic.html#loss_functions) | [№1228 — MSE с нуля](https://www.deep-ml.com/problems/1228) · Easy | Посчитай среднюю квадратичную потерю на выборке и проверь, как одна крупная ошибка влияет на среднее. |
| [Линейная регрессия и МНК](https://schmidtml.ru/ai/ml/classic.html#regression) | [№14 — линейная регрессия через нормальное уравнение](https://www.deep-ml.com/problems/14) · Easy | Найди коэффициенты аналитически. Проверь, как в матрице признаков представлен свободный член. |
| [Потери классификации — кросс-энтропия](https://schmidtml.ru/ai/ml/classic.html#clf-losses) | [№134 — многоклассовая кросс-энтропия](https://www.deep-ml.com/problems/134) · Easy | Усредни штраф по объектам. Проверь, что происходит, когда вероятность истинного класса близка к нулю. |
| [Потери классификации — бинарная кросс-энтропия](https://schmidtml.ru/ai/ml/classic.html#clf-losses) | [№263 — Binary Cross-Entropy](https://www.deep-ml.com/problems/263) · Easy | Проверь вклад объектов обоих классов и обработку вероятностей на границе диапазона. |
| [Потери классификации — Focal Loss](https://schmidtml.ru/ai/ml/classic.html#clf-losses) | [№255 — Focal Loss](https://www.deep-ml.com/problems/255) · Medium | Проследи, как фокусирующий параметр меняет вклад лёгких примеров, а веса классов — вклад редких меток. |
| [Потери регрессии — Huber](https://schmidtml.ru/ai/ml/classic.html#regr-losses) | [№192 — функция потерь Хьюбера](https://www.deep-ml.com/problems/192) · Medium | Проверь переход от квадратичного штрафа к линейному и сравни чувствительность к выбросам с MSE. |

## Блок 3. Метрики классификации

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Метрики классификации — бинарный F1](https://schmidtml.ru/ai/ml/classic.html#classification_metrics) | [№91 — F1](https://www.deep-ml.com/problems/91) 🟢 · Easy | Проверь влияние FP и FN на F1 и случай без положительных предсказаний. [Практика по бинарным метрикам](https://schmidtml.ru/ai/practise/classic_ml.html#metrics-clf-bin). |
| [Определение бинарных метрик — матрица ошибок](https://schmidtml.ru/ai/ml/classic.html#binary_clf_metrics_def) | [№75 — бинарная матрица ошибок](https://www.deep-ml.com/problems/75) · Easy | Разложи предсказания на TP, FP, TN и FN. Проверь порядок строк и столбцов в условии. |
| [Метрики многоклассовой классификации — матрица ошибок](https://schmidtml.ru/ai/ml/classic.html#multiclass_clf_metrics) | [№193 — матрица ошибок](https://www.deep-ml.com/problems/193) · Medium | Сравни нормировку по истинным и предсказанным классам. В [Раннем выявлении риска отчисления I](https://schmidtml.ru/ai/practise/classic_ml.html#students-dropout-part1) найди, с каким классом модель чаще путает `Dropout`. |
| [Метрики многоклассовой классификации — Macro F1](https://schmidtml.ru/ai/ml/classic.html#multiclass_clf_metrics) | [№833 — Macro F1](https://www.deep-ml.com/problems/833) · Medium | Проверь, как низкий F1 для редкого `Dropout` влияет на среднее по классам. [Практика по многоклассовым метрикам](https://schmidtml.ru/ai/practise/classic_ml.html#metrics-clf-multi). |
| [Метрики многоклассовой классификации — Weighted F1](https://schmidtml.ru/ai/ml/classic.html#multiclass_clf_metrics) | [№835 — Weighted F1](https://www.deep-ml.com/problems/835) · Medium | Взвесь F1 каждого класса по числу его истинных объектов. Сравни результат с Macro F1 при дисбалансе. |
| [Вероятность классификации — ROC AUC](https://schmidtml.ru/ai/ml/classic.html#probability_clf) | [№277 — ROC AUC](https://www.deep-ml.com/problems/277) · Medium | Посчитай площадь под ROC-кривой по оценкам модели. Проверь обработку объектов с одинаковым скором. |
| [Оптимизация метрик классификации — PR-кривая](https://schmidtml.ru/ai/ml/classic.html#clf_metrics_optimization) | [№278 — PR-кривая](https://www.deep-ml.com/problems/278) · Medium | Сравни precision и recall при разных порогах. В [Конверсии в интернет-магазине I](https://schmidtml.ru/ai/practise/classic_ml.html#online-shoppers-part1) отдельно проверь Average Precision на валидации. |

## Блок 4. Метрики регрессии

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Метрики регрессии — MAE](https://schmidtml.ru/ai/ml/classic.html#regression_metrics) | [№93 — средняя абсолютная ошибка](https://www.deep-ml.com/problems/93) · Easy | Проверь, как меняется MAE после одной крупной ошибки. Интерпретируй результат в единицах таргета. |
| [Метрики регрессии — RMSE](https://schmidtml.ru/ai/ml/classic.html#regression_metrics) | [№71 — корень из среднеквадратичной ошибки](https://www.deep-ml.com/problems/71) · Easy | На тех же прогнозах сравни, насколько увеличиваются RMSE и MAE при крупной ошибке. |
| [Метрики регрессии — R²](https://schmidtml.ru/ai/ml/classic.html#regression_metrics) | [№69 — R²](https://www.deep-ml.com/problems/69) · Easy | Проверь идеальный прогноз и прогноз хуже константного прогноза по среднему. [Практика по метрикам регрессии](https://schmidtml.ru/ai/practise/classic_ml.html#metrics-regr). |
| [Метрики регрессии — MAPE](https://schmidtml.ru/ai/ml/classic.html#regression_metrics) | [№2210 — MAPE, sMAPE и MASE](https://www.deep-ml.com/problems/2210) · Easy | Проследи, как близкие к нулю истинные значения влияют на относительную ошибку. |
| [Квантили абсолютной ошибки](https://schmidtml.ru/ai/ml/classic.html#regression_error_percentiles) | [№293 — квантили P50, P95 и P99](https://www.deep-ml.com/problems/293) · Easy | Перенеси расчёт квантилей с задержек на абсолютные ошибки модели. Сравни медиану с ошибками в хвосте распределения. |
| [Conformal prediction](https://schmidtml.ru/ai/ml/classic.html#conformal_prediction) | Подходящей задачи нет | Для проверки понимания различай калибровочную выборку и данные для оценки покрытия интервалов. |
| [D² score](https://schmidtml.ru/ai/ml/classic.html#d2_score) | Подходящей задачи нет | Сопоставь выбранную функцию потерь с оптимальным для неё константным прогнозом. |

## Блок 5. Разбиение данных и кросс-валидация

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Train/validation/test split](https://schmidtml.ru/ai/ml/classic.html#train_val_test_split) | [№1058 — случайное разбиение на train, validation и test](https://www.deep-ml.com/problems/1058) · Easy | Повтори разбиение с тем же seed и проверь размеры частей. Отложи test для финальной оценки. |
| [Кросс-валидация](https://schmidtml.ru/ai/ml/classic.html#cross_validation) | [№839 — предсказания вне обучающего фолда](https://www.deep-ml.com/problems/839) · Medium | Собери OOF-прогнозы в исходном порядке строк. Проверь, что прогноз каждого объекта получен на модели, обученной без него. |
| [Стратификация](https://schmidtml.ru/ai/ml/classic.html#stratification) | [№275 — стратифицированное разбиение](https://www.deep-ml.com/problems/275) · Medium | Проверь сохранение доли редкого класса. В [Конверсии в интернет-магазине I](https://schmidtml.ru/ai/practise/classic_ml.html#online-shoppers-part1) сравни долю покупок в train и test. |
| [k-Fold](https://schmidtml.ru/ai/ml/classic.html#k-fold) | [№18 — индексы для k-Fold](https://www.deep-ml.com/problems/18) · Medium | Проверь, что каждый объект попадает в проверочный фолд ровно один раз, включая случай, когда размер выборки не делится на k. |
| [Leave-One-Out](https://schmidtml.ru/ai/ml/classic.html#leave_one_out) | [№18 — k-Fold при k, равном размеру выборки](https://www.deep-ml.com/problems/18) · Medium | Проверь, что в каждом проверочном фолде один объект. Оцени, сколько раз придётся обучить модель. |
| [Stratified K-Fold](https://schmidtml.ru/ai/ml/classic.html#stratified_k_fold) | [№840 — стратифицированный k-Fold](https://www.deep-ml.com/problems/840) · Medium | Проверь распределение классов по фолдам и связь числа фолдов с размером самого редкого класса. |

## Блок 6. Bias-variance, регуляризация и гиперпараметры

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Bias-Variance decomposition](https://schmidtml.ru/ai/ml/classic.html#bias_variance_decomposition) | [№804 — смещение и разброс по bootstrap-прогнозам](https://www.deep-ml.com/problems/804) · Medium | Разложи MSE по прогнозам нескольких моделей. Проверь, как постоянное смещение и разброс прогнозов меняют разные слагаемые. |
| [Регуляризация — L2](https://schmidtml.ru/ai/ml/classic.html#regularization) | [№43 — функция потерь Ridge](https://www.deep-ml.com/problems/43) · Easy | Добавь штраф за большие коэффициенты. Проверь, как его вес влияет на целевую функцию. |
| [Регуляризация — L1](https://schmidtml.ru/ai/ml/classic.html#regularization) | [№50 — Lasso методом ISTA](https://www.deep-ml.com/problems/50) · Medium | Проверь, какие коэффициенты обнуляются при росте штрафа и как обрабатывается свободный член. |
| [Гиперпараметры](https://schmidtml.ru/ai/ml/classic.html#hyperparameters) | [№288 — Grid Search](https://www.deep-ml.com/problems/288) · Medium | Перебери сетку гиперпараметров и выбери комбинацию по оценке на отложенной выборке. |
| [Bayesian optimization](https://schmidtml.ru/ai/ml/classic.html#bayesian_optimization) | [№2181 — Expected Improvement](https://www.deep-ml.com/problems/2181) · Medium | Реализуй функцию приобретения. Проверь, как ожидаемое улучшение зависит от прогноза и неопределённости. |

## Блок 7. EDA и предобработка данных

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [EDA — разведывательный анализ данных](https://schmidtml.ru/ai/ml/classic.html#eda) | [№2177 — автоматическое профилирование данных](https://www.deep-ml.com/problems/2177) · Medium | Собери сводку по типам, пропускам, числу уникальных значений и выбросам. Проверь, какие столбцы требуют дополнительной проверки. |
| [Предобработка табличных данных](https://schmidtml.ru/ai/ml/classic.html#tabular_preprocessing) | [№845 — преобразования по группам столбцов](https://www.deep-ml.com/problems/845) · Medium | Примени разные преобразования к разным группам столбцов. Проследи за порядком признаков после объединения. |
| [Масштабирование признаков](https://schmidtml.ru/ai/ml/classic.html#feature_scaling) | [№842 — StandardScaler с `fit` и `transform`](https://www.deep-ml.com/problems/842) · Medium | Вычисли статистики на train и примени их к новым данным. Проверь обработку константного столбца. |
| [Кодирование категориальных признаков](https://schmidtml.ru/ai/ml/classic.html#categorical_encoding) | [№34 — One-Hot Encoding](https://www.deep-ml.com/problems/34) · Easy | Проверь соответствие категории её столбцу. В [House Prices I](https://schmidtml.ru/ai/practise/classic_ml.html#house-prices-part1) проследи, как сохраняется порядок столбцов при обработке новых данных. |
| [Кодирование категориальных признаков — Target Encoding](https://schmidtml.ru/ai/ml/classic.html#categorical_encoding) | [№2179 — Target Encoding со сглаживанием и OOF](https://www.deep-ml.com/problems/2179) · Medium | Проверь, как сглаживание влияет на редкие категории и какие строки используются для расчёта кодов каждого фолда. |
| [Заполнение пропусков](https://schmidtml.ru/ai/ml/classic.html#imputation) | [№354 — заполнение пропусков](https://www.deep-ml.com/problems/354) · Medium | Сравни заполнение средним, медианой и модой. Проверь, как выброс влияет на значение для заполнения. |
| [MiceForest](https://schmidtml.ru/ai/ml/classic.html#miceforest) | Подходящей задачи нет | Здесь важны итеративное восстановление столбцов моделями и получение нескольких заполненных наборов. |

## Блок 8. Дисбаланс классов, отбор признаков и пайплайн

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Дисбаланс классов — SMOTE](https://schmidtml.ru/ai/ml/classic.html#smote) | [№357 — генерация объектов методом SMOTE](https://www.deep-ml.com/problems/357) · Medium | Проверь, где появляются синтетические точки. В эксперименте применяй SMOTE внутри обучающего фолда. |
| [Дисбаланс классов — веса классов](https://schmidtml.ru/ai/ml/classic.html#smote) | [№2310 — взвешенная кросс-энтропия](https://www.deep-ml.com/problems/2310) · Easy | Проверь, как веса меняют вклад редких и частых классов в потерю и её градиент. |
| [RFECV — рекурсивное исключение признаков](https://schmidtml.ru/ai/ml/classic.html#rfecv) | [№2178 — рекурсивный отбор признаков (RFE)](https://www.deep-ml.com/problems/2178) · Medium | Потренируй исключение признаков с пересчётом важностей. В RFECV число оставшихся признаков выбирают по кросс-валидации. |
| [Пайплайн классической ML-модели — baseline](https://schmidtml.ru/ai/ml/classic.html#classic_ml_workflow) | [№848 — базовый регрессор](https://www.deep-ml.com/problems/848) · Medium | Для [House Prices I](https://schmidtml.ru/ai/practise/classic_ml.html#house-prices-part1) получи медианный прогноз по train и измерь MAE на валидации. |
| [Пайплайн классической ML-модели — композиция](https://schmidtml.ru/ai/ml/classic.html#classic_ml_workflow) | [№844 — цепочка преобразований и модели](https://www.deep-ml.com/problems/844) · Medium | Проследи, какие шаги обучаются на train и в каком порядке применяются к новым данным. |
| [Пайплайн классической ML-модели — утечка таргета](https://schmidtml.ru/ai/ml/classic.html#classic_ml_workflow) | [№1359 — поиск подозрительных признаков](https://www.deep-ml.com/problems/1359) · Medium | Используй корреляцию как сигнал для проверки происхождения признака. Проверь доступность `PageValues` на момент прогноза в [Конверсии в интернет-магазине I](https://schmidtml.ru/ai/practise/classic_ml.html#online-shoppers-part1). |

## Блок 9. Базовые алгоритмы классификации

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Логистическая регрессия — обучение](https://schmidtml.ru/ai/ml/classic.html#logistic_regression) | [№106 — обучение логистической регрессии градиентным спуском](https://www.deep-ml.com/problems/106) · Hard | Свяжи вероятности, кросс-энтропию и обновление весов. Проверь, уменьшается ли потеря при разумном размере шага. |
| [Логистическая регрессия — многоклассовый softmax](https://schmidtml.ru/ai/ml/classic.html#logistic_regression) | [№1368 — вероятности многоклассовой логистической модели](https://www.deep-ml.com/problems/1368) · Medium | Получи распределение вероятностей по классам с одним опорным классом. Проверь численную устойчивость для больших логитов. |
| [KNN](https://schmidtml.ru/ai/ml/classic.html#knn) | [№1788 — вероятностный kNN](https://www.deep-ml.com/problems/1788) · Medium | Получи вероятности классов по меткам соседей. Сравни прогнозы при разных k и метриках расстояния. |
| [Наивный байесовский классификатор](https://schmidtml.ru/ai/ml/classic.html#naive_bayes) | [№140 — Bernoulli Naive Bayes](https://www.deep-ml.com/problems/140) · Medium | Соедини априорные вероятности классов и вероятности бинарных признаков. Проверь, зачем нужно сглаживание. |
| [SVM](https://schmidtml.ru/ai/ml/classic.html#svm) | [№814 — линейный SVM с мягким зазором](https://www.deep-ml.com/problems/814) · Medium | Реши двойственную задачу покоординатным спуском. Проследи, как параметр C ограничивает двойственные коэффициенты. |

## Блок 10. Решающие деревья

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Решающие деревья](https://schmidtml.ru/ai/ml/classic.html#decision_trees) | [№20 — обучение дерева классификации](https://www.deep-ml.com/problems/20) · Hard | Построй дерево рекурсивно по информационному выигрышу. Проверь условия остановки и выбор класса в листе. |
| [Критерии ветвления](https://schmidtml.ru/ai/ml/classic.html#decision_tree_criteria) | [№138 — лучшее разбиение по Джини](https://www.deep-ml.com/problems/138) · Medium | Сравни признаки и пороги по снижению взвешенной нечистоты. Проверь влияние размера дочерних узлов. |
| [Деревья для регрессии](https://schmidtml.ru/ai/ml/classic.html#decision_tree_regression) | [№286 — дерево регрессии](https://www.deep-ml.com/problems/286) · Medium | Свяжи критерий разбиения со средним прогнозом в листе. Проверь форму прогноза на одном непрерывном признаке. |
| [Плюсы и минусы решающих деревьев](https://schmidtml.ru/ai/ml/classic.html#tree_pros_cons) | [№805 — разбиение по уменьшению дисперсии](https://www.deep-ml.com/problems/805) · Medium | Посмотри, как порог по одному признаку делит пространство. Сравни варианты разбиения при небольшой правке таргета. |
| [Регуляризация дерева](https://schmidtml.ru/ai/ml/classic.html#tree_regularization) | [№285 — cost-complexity pruning](https://www.deep-ml.com/problems/285) · Medium | Посчитай эффективный параметр обрезки для узлов. Проверь, как удаление поддерева меняет ошибку и число листьев. |

## Блок 11. Ансамбли и бустинг

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Bagging](https://schmidtml.ru/ai/ml/classic.html#ensembles_bagging) | [№810 — бэггинг по подвыборкам объектов и признаков](https://www.deep-ml.com/problems/810) · Medium | Построй прогнозы на заданных подвыборках и усредни их. Проверь, как выбор объектов и признаков меняет прогнозы базовых моделей. |
| [Random Forest](https://schmidtml.ru/ai/ml/classic.html#random_forest) | [№807 — случайный лес с нуля для классификации](https://www.deep-ml.com/problems/807) · Medium | Проверь bootstrap, случайный выбор признаков в узлах и голосование. В [House Prices II](https://schmidtml.ru/ai/practise/classic_ml.html#house-prices-part2) перенеси идею ансамбля на регрессию. |
| [Boosting](https://schmidtml.ru/ai/ml/classic.html#ensembles_boosting) | [№1858 — LogitBoost на деревьях глубины 1](https://www.deep-ml.com/problems/1858) · Medium | Проследи, как текущий ансамбль меняет веса и числовые цели для следующего слабого алгоритма. |
| [Gradient Boosting](https://schmidtml.ru/ai/ml/classic.html#gradient_boosting) | [№344 — один шаг градиентного бустинга для регрессии](https://www.deep-ml.com/problems/344) · Medium | Проследи обновление прогноза по остаткам и влияние learning rate. [Практика House Prices II](https://schmidtml.ru/ai/practise/classic_ml.html#house-prices-part2). |
| [XGBoost](https://schmidtml.ru/ai/ml/classic.html#xgboost_catboost_lightgbm) | [№347 — веса листьев и выигрыш разбиения в XGBoost](https://www.deep-ml.com/problems/347) · Medium | Проверь вклад градиентов, вторых производных и регуляризации в оценку разбиения. |
| [CatBoost](https://schmidtml.ru/ai/ml/classic.html#xgboost_catboost_lightgbm) | Подходящей задачи нет | Для этой темы важны кодирование категорий по предыдущим объектам перестановки и ordered boosting. |
| [LightGBM](https://schmidtml.ru/ai/ml/classic.html#xgboost_catboost_lightgbm) и [HistGradientBoosting](https://schmidtml.ru/ai/ml/classic.html#hist_gradient_boosting) — гистограммное ветвление | [№811 — поиск разбиения по гистограммам](https://www.deep-ml.com/problems/811) · Medium | Найди лучший порог по бинам градиентов и вторых производных. Задача охватывает общий механизм гистограммного ветвления. |
| [Stacking и blending](https://schmidtml.ru/ai/ml/classic.html#stacking) | [№346 — стекинг классификаторов](https://www.deep-ml.com/problems/346) · Hard | Собери OOF-прогнозы для обучения метамодели. Для blending с отдельной отложенной выборкой подходящей задачи нет. |

## Блок 12. Кластеризация

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [Кластеризация — выбор числа кластеров](https://schmidtml.ru/ai/ml/classic.html#clustering) | [№827 — метод локтя для K-Means](https://www.deep-ml.com/problems/827) · Medium | Сравни внутрикластерную сумму квадратов для нескольких k. Проверь, насколько ясно выражен локоть. |
| [Метрики кластеризации](https://schmidtml.ru/ai/ml/classic.html#clustering_metrics) | [№254 — коэффициент силуэта](https://www.deep-ml.com/problems/254) · Medium | Сравни расстояние до своего кластера с расстоянием до ближайшего другого кластера. Проверь случай кластера из одной точки. |
| [KMeans](https://schmidtml.ru/ai/ml/classic.html#kmeans) | [№17 — алгоритм K-Means](https://www.deep-ml.com/problems/17) · Medium | Чередуй назначение точек и пересчёт центроидов. Сравни результаты при разных начальных центрах. |
| [KMedoids](https://schmidtml.ru/ai/ml/classic.html#kmedoids) | [№1890 — K-Medoids и перестановки PAM](https://www.deep-ml.com/problems/1890) · Medium | Выбирай центр из объектов выборки по матрице расстояний. Проследи, как замена медоида влияет на суммарное расстояние. |
| [KMeans++](https://schmidtml.ru/ai/ml/classic.html#kmeans++) | [№362 — инициализация K-Means++](https://www.deep-ml.com/problems/362) · Medium | Проверь, как расстояние до ближайшего выбранного центра влияет на вероятность выбора новой точки. |
| [DBSCAN](https://schmidtml.ru/ai/ml/classic.html#dbscan) | [№259 — алгоритм DBSCAN](https://www.deep-ml.com/problems/259) · Medium | Различай ядровые, граничные и шумовые точки. Проверь, как `eps` и `min_samples` меняют результат. |
| [Иерархическая кластеризация](https://schmidtml.ru/ai/ml/classic.html#hierarchical) | [№364 — агломеративная кластеризация](https://www.deep-ml.com/problems/364) · Medium | Сравни порядок слияний при single, complete и average linkage на одном наборе точек. |
| [Спектральная кластеризация](https://schmidtml.ru/ai/ml/classic.html#spectral) | [№824 — спектральная кластеризация через лапласиан графа](https://www.deep-ml.com/problems/824) · Medium | Разбери переход от матрицы близости к собственным векторам и последующую кластеризацию строк вложения. |

## Блок 13. Снижение размерности

| Тема Шмидта | Задача Deep-ML (кликабельная ссылка) | Комментарий |
| --- | --- | --- |
| [PCA](https://schmidtml.ru/ai/ml/classic.html#pca) | [№19 — метод главных компонент](https://www.deep-ml.com/problems/19) · Medium | Найди направления максимальной дисперсии. Проверь порядок компонент и неоднозначность знака собственного вектора. |
| [MDS](https://schmidtml.ru/ai/ml/classic.html#mds) | [№818 — классическое многомерное шкалирование](https://www.deep-ml.com/problems/818) · Medium | Восстанови координаты из попарных расстояний. Сверь расстояния между точками до и после снижения размерности. |
| [SNE](https://schmidtml.ru/ai/ml/classic.html#sne) | [№1885 — вероятности соседства и перплексия](https://www.deep-ml.com/problems/1885) · Medium | Для SNE отработай общую с t-SNE часть `conditional_p`. Проверь, как ширина гауссового ядра влияет на распределение вероятностей соседства. |
| [t-SNE](https://schmidtml.ru/ai/ml/classic.html#tsne) | [№352 — градиент t-SNE](https://www.deep-ml.com/problems/352) · Medium | Потренируй вычисление градиента по координатам вложения. Проследи роль распределения Стьюдента для расстояний в проекции. |
| [UMAP](https://schmidtml.ru/ai/ml/classic.html#umap) | Подходящей задачи нет | При сравнении проекций проверь влияние `n_neighbors` на локальную структуру и `min_dist` на плотность точек во вложении. |
