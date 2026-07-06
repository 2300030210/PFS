Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#difference
a={1,2,3,4,5,6,7}
b={2,3,4,10,11,12,13}
a.difference(b)
{1, 5, 6, 7}
a={2,3,4,5,6,7,8,9)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
>>> a={2,3,4,5,6,7,8,9}
>>> b={5,6,7,8,9,10,11,12}
>>> a.symmetric_difference(b)
{2, 3, 4, 10, 11, 12}
>>> b.symmetric_difference(a)
{2, 3, 4, 10, 11, 12}
>>> #update
>>> a={1,2,3,4,5}
>>> b={4,5,6,7,8}
>>> a.update(b)
>>> a
{1, 2, 3, 4, 5, 6, 7, 8}
>>> a
{1, 2, 3, 4, 5, 6, 7, 8}
>>> b.update(b)
>>> b
{4, 5, 6, 7, 8}
>>> b.update(a)
>>> b
{1, 2, 3, 4, 5, 6, 7, 8}
>>> b
{1, 2, 3, 4, 5, 6, 7, 8}
>>> #intersection_update
>>> a={1,2,3,4,5,6,7,8,10}
>>> b={2,4,6,7,10,11,12}
>>> a
{1, 2, 3, 4, 5, 6, 7, 8, 10}
>>> a.intersection_update(b)
>>> a
{2, 4, 6, 7, 10}
>>> a
{2, 4, 6, 7, 10}
>>> b
{2, 4, 6, 7, 10, 11, 12}
>>> b.intersection_update(a)
>>> b
{2, 4, 6, 7, 10}
>>> #differnce update()
>>> a={2,3,4,5,6,7,8}
>>> b={1,5,6,7,8,9,10}
>>> a.difference_update(b)
>>> a
{2, 3, 4}
>>> a
{2, 3, 4}
>>> b.difference_update(a)
>>> b
{1, 5, 6, 7, 8, 9, 10}
>>> b
{1, 5, 6, 7, 8, 9, 10}
#symmetric difference_update
a={2,3,4,5,6,7,8,9}
b={5,6,7,8,9,10,11}
a.symmetric_difference_update(a)
a
set()
a
set()
#newset
