# Source notes · 资料与用途

The counts come from our synthetic grid. The paper and technical references explain the design and its limits.

- [PEP 485 讨论接近零、对称性和绝对容差。本文另外指定可信参考值。](https://peps.python.org/pep-0485/)

- [math.isclose 按较大幅值定相对项。用 math.ulp 和 nextafter 测量阈值附近的间距。](https://docs.python.org/3/library/math.html)

- [Fraction 从浮点数还原实际有理值。它不能猜回解析前的十进制字串。](https://docs.python.org/3/library/fractions.html)

- [Decimal 区分字符串输入和二进制输入。量化实验使用最近偶数舍入。](https://docs.python.org/3/library/decimal.html)

- [Python 浮点教程解释为何打印相同的短十进制数不保证计算路径一致。](https://docs.python.org/3/tutorial/floatingpoint.html)

- [NumPy isclose 把两项容差相加，第二个参数决定参考方向。本文独立实现公式。](https://numpy.org/doc/stable/reference/generated/numpy.isclose.html)

- [NumPy allclose 聚合整个数组。单个失败足以改变整体布尔值，需保留逐行判定。](https://numpy.org/doc/stable/reference/generated/numpy.allclose.html)

- [assert_allclose 的形状、类型和 NaN 选项会改变批量检查，实验限定有限标量。](https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html)

- [nextafter 取向指定方向相邻的浮点数，作为只放宽一步的对照。](https://numpy.org/doc/stable/reference/generated/numpy.nextafter.html)

- [spacing 给出局部可表示间距。小误差附近的间距和大读数附近不同。](https://numpy.org/doc/stable/reference/generated/numpy.spacing.html)

- [finfo 的 eps 定义在 1 附近，不能直接充当电流单位下的容差。](https://numpy.org/doc/stable/reference/generated/numpy.finfo.html)

- [sys.float_info 的 radix 和 mant_dig 核查 Python 运行时的精度。](https://docs.python.org/3/library/sys.html)

- [json.loads 的 parse_float 允许保留十进制输入，后续仍要限制位数及范围。](https://docs.python.org/3/library/json.html)

- [RFC 8259 第 6 节说明数字的互操作性约束。JSON 文本自身不能指定下游运算精度。](https://www.rfc-editor.org/rfc/rfc8259.html)

- [Python 的 float.hex 和 as_integer_ratio 可保存可复核的二进制值。](https://docs.python.org/3/library/stdtypes.html)

- [MDN 对 Number.EPSILON 的量级限定，解释为何不应统一加一个常数。](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON)

- [Number.MAX_SAFE_INTEGER 限制 JavaScript 整数乘积。本例的最大中间量在安全范围内。](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER)

- [NIST 公布 SI 前缀与十进制倍率。绝对容差和读数一起换单位。](https://www.nist.gov/pml/owm/metric-si-prefixes)

- [BIPM 的 micro、nano、pico 定义，复核 0.001 nA 等于 1 pA。](https://www.bipm.org/en/measurement-units/si-prefixes)

- [pytest.approx 的参考方向是测试合同的一部分，换断言库时需核实默认值。](https://docs.pytest.org/en/stable/reference/reference.html)

- [GSL 的 gsl_fcmp 按指数缩放，不能将所有名为相对比较的实现视为同一规则。](https://www.gnu.org/software/gsl/doc/html/math.html)

- [Boost 区分相对距离和浮点数之间的步数。本文单步对照只移动上限。](https://www.boost.org/doc/libs/latest/libs/math/doc/html/math_toolkit/float_comparison.html)

- [HLE-Verified v4 图 4 说明评测项目可分组件审查，未用其数据推断本实验频率。](https://arxiv.org/abs/2602.13964v4)

- [Goldberg 对相消和操作数先前舍入的区分，用于检验 8 nA 减 6 nA 的例子。](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)

- [ECMAScript Number 的 binary64 语义用于第二套验证。两个语言实现共享表示限制。](https://tc39.es/ecma262/multipage/ecmascript-data-types-and-values.html)
