%global srcname numpy

Name:           python3-numpy
Version:        2.4.0
Release:        1%{?dist}
Summary:        Fundamental array computing library for Python 3
Summary(ru):    Библиотека NumPy для Python 3: многомерные массивы, матрицы и математические функции
License:        BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0
URL:            https://pypi.python.org/pypi/numpy
Source0:        https://files.pythonhosted.org/packages/source/n/numpy/numpy-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cython3
BuildRequires:  lapack-devel
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  unzip

# RU: Условие сохранено в исходном виде: зависимости для тестов добавляются только при явном определении макроса with_check.
# EN: Condition preserved as-is: test dependencies are added only when the with_check macro is explicitly defined.
%if 0%{?with_check}
BuildRequires:  python3-hypothesis
BuildRequires:  python3-pytest
BuildRequires:  python3-test
BuildRequires:  python3-typing-extensions
%endif

Requires:       lapack
Requires:       python3

%description
NumPy is the fundamental package for scientific computing with Python. It
provides a powerful N-dimensional array object and a large library of
high-level mathematical functions operating on these arrays.

%description -l ru
NumPy — фундаментальная библиотека для научных вычислений на Python. Она
предоставляет мощные средства для работы с многомерными массивами и матрицами,
а также большой набор высокоуровневых математических функций для работы с ними.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
%{pyproject_wheel}

%install
%{pyproject_install}

%check
PATH=%{buildroot}%{_bindir}:${PATH} \
PYTHONPATH=%{buildroot}%{python3_sitelib} \
%python3 runtests.py --no-build

%files
%defattr(-,root,root,-)
%{_bindir}
%{python3_sitelib}

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
