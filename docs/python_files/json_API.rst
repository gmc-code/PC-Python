==========================
json API
==========================

| API stands for Application Programming Interface.
| The API defines how two applications communicate with each other using requests and responses.

| Corey Schafer video See: https://www.youtube.com/watch?v=9N6a-VLBa2I&list=RDCMUCCezIgC97PvUuR4_gbFUs5g&start_radio=1&rv=9N6a-VLBa2I&t=1
| Socratica video See: https://www.youtube.com/watch?v=LosIGgon_KM&list=RDCMUCW6TXMZ5Pq6yL6_k5NZ2e0Q&index=13

| docs See: https://docs.python.org/3/library/urllib.request.html
| urllib tutorial See: https://realpython.com/urllib-request/

| Free weather API See: https://open-meteo.com/

Syntax Summary
--------------

.. code-block:: python

    import json
    from urllib.request import urlopen

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max"
    with urlopen(url) as response:      # ask the web server for data
        source = response.read()        # the reply as bytes
    data = json.loads(source)           # bytes/str -> Python dict

    temps = data["daily"]["temperature_2m_max"]

.. list-table::
    :widths: 38 62
    :header-rows: 1

    *   - **Term / syntax**
        - **Meaning**
    *   - API
        - Application Programming Interface: a web address that returns **data** (often JSON) instead of a web page
    *   - Endpoint
        - the main part of the URL, e.g. ``https://api.open-meteo.com/v1/forecast``
    *   - Query parameters
        - the part after ``?``, joined by ``&``: ``?latitude=-37.81&longitude=144.96``
    *   - ``urlopen(url)``
        - sends the request and opens the reply
    *   - ``response.read()``
        - reads the reply as **bytes**
    *   - ``response.status``
        - ``200`` means OK; ``404`` means not found
    *   - ``json.loads(source)``
        - turns the JSON reply into a dictionary
    *   - ``urlencode(dict)``
        - builds query parameters safely from a dictionary (``from urllib.parse import urlencode``)
    *   - ``data["daily"]["time"]``
        - dig into the nested dictionary to get the list you need
    *   - ``zip(a, b, c)``
        - pair up lists that share the same order (date, min, max)
    *   - ``try`` / ``except URLError``
        - handle no internet or a bad address (``from urllib.error import URLError``)

.. admonition:: Working with an API
    :class: tip

    #. Read the API's documentation to build the URL.
    #. Paste the URL into a browser first to see the JSON it returns.
    #. Work out the **keys** you need, then write the code.
    #. Save a copy of the JSON to a file while testing, so you do not have to download it every time.

----

Getting free weather data from the web
----------------------------------------

| The free API provides weather data. See: https://open-meteo.com/
| Use the form at: https://open-meteo.com/en/docs#api_form
| Enter Melbourne as the city and use the daily checkboxes to generate the url below.
| The url below is for Melbourne daily max and min temperatures for the next 7 days.
| The built-in python library, urllib, is used to get the web data from the url.
| The syntax for urlopen and read is below.

.. code-block:: python

    from urllib.request import urlopen

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max,temperature_2m_min&timezone=Australia%2FSydney"
    with urlopen(url) as response:
        source = response.read()
    print(source)


| The data returned from the url above is for "2023-01-17" to "2023-01-23".
| The response is a byte string indicated by "b'".

.. code-block::

    b'{"latitude":-37.75,"longitude":145.0,"generationtime_ms":0.2799034118652344,"utc_offset_seconds":39600,"timezone":"Australia/Sydney","timezone_Abbriation":"AEDT","elevation":98.0,"daily_units":{"time":"iso8601","temperature_2m_max":"\xc2\xb0C","temperature_2m_min":"\xc2\xb0C"},"daily":{"time":["2023-01-17","2023-01-18","2023-01-19","2023-01-20","2023-01-21","2023-01-22","2023-01-23"],"temperature_2m_max":[36.6,26.4,19.0,22.9,26.4,28.0,27.2],"temperature_2m_min":[19.0,14.6,13.3,12.8,14.1,16.1,17.0]}}'

----

urlopen function
------------------

| The full syntax is at: https://docs.python.org/3/library/urllib.request.html#urllib.request.urlopen

| The most used syntax is:

.. py:function:: urlopen(url)

    :param url: a URL, which is a string

    | Returns a **http.client.HTTPResponse** object.

----

read function
------------------

| See: https://docs.python.org/3/library/http.client.html#http.client.HTTPResponse.read

| The syntax is:

.. py:function:: HTTPResponse.read([amt])

    :param amt: the number of bytes to read. Omit by default so that the whole body is returned.

    | Reads and returns the response body

----

Reading weather json
------------------------------------------

| The code below takes the source and loads it into a json object, data.
| Then the data is dumped to view the keys so that the dates and temperatures can be indexed.

.. code-block:: python

    import json
    from urllib.request import urlopen

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max,temperature_2m_min&timezone=Australia%2FSydney"
    with urlopen(url) as response:
        source = response.read()
    data = json.loads(source)
    print(json.dumps(data, indent=4))


| Snippets of the json dump are below to help identify the keys for the weather data.

.. code-block::

    {
        "latitude": -37.75,
        "longitude": 145.0,
        ...
        },
        "daily": {
            "time": [
                "2023-01-17",
                ...
                "2023-01-23"
            ],
            "temperature_2m_max": [
                36.7,
                ...
                28.6
            ],
            "temperature_2m_min": [
                19.0,
                ...
                16.7
            ]
        }
    }

| The keys needed are:
| data["daily"]["time"]
| data["daily"]["temperature_2m_max"]
| data["daily"]["temperature_2m_min"]
| Each of these keys returns a list of 7 values, of which 2 are shown in the snippets above.


| The code below uses the keys identifies above to place the weather data lists in 3 variables: dates_list, max_list, min_list.
| The 3 lists hold their data in sequence. The first values in each list are for the same date.
| The zip function is used on the 3 lists so that they can be iterated over together.
| The weather data is printed out below.

.. code-block:: python

    import json
    from urllib.request import urlopen

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max,temperature_2m_min&timezone=Australia%2FSydney"
    with urlopen(url) as response:
        source = response.read()
    data = json.loads(source)
    dates_list = data["daily"]["time"]
    max_list = data["daily"]["temperature_2m_max"]
    min_list = data["daily"]["temperature_2m_min"]

    for day, min, max in zip(dates_list, min_list, max_list):
        print(day, min, max)


.. code-block::

    2023-01-17 19.0 36.7
    2023-01-18 14.6 24.7
    2023-01-19 13.5 19.0
    2023-01-20 13.0 22.3
    2023-01-21 14.4 26.7
    2023-01-22 15.9 26.7
    2023-01-23 16.7 28.6

| To add headings to the printed data the following code is used.
| Padding has to be added to align the headings to the data.
| The string lenths for each header are in the paddings list.
| A list comprehension, ``padded_header = [h.ljust(p) for h, p in zip(header,paddings)]``, is used to build the list of padded strings.

.. code-block:: python

    header = ["day", "min", "max"]
    paddings = [11, 5, 5]
    padded_header = [h.ljust(p) for h, p in zip(header,paddings)]
    for head_str in padded_header:
        print(head_str, end='')
    print()


| The full code is below

.. code-block:: python

    import json
    from urllib.request import urlopen

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max,temperature_2m_min&timezone=Australia%2FSydney"
    with urlopen(url) as response:
        source = response.read()
    data = json.loads(source)
    dates_list = data["daily"]["time"]
    max_list = data["daily"]["temperature_2m_max"]
    min_list = data["daily"]["temperature_2m_min"]

    header = ["day", "min", "max"]
    paddings = [11, 5, 5]
    padded_header = [h.ljust(p) for h, p in zip(header,paddings)]
    for head_str in padded_header:
        print(head_str, end='')
    print()

    for day, min, max in zip(dates_list, min_list, max_list):
        print(day, min, max)


.. code-block::

    day        min  max
    2023-01-17 19.0 36.7
    2023-01-18 14.6 24.7
    2023-01-19 13.5 19.0
    2023-01-20 13.0 22.3
    2023-01-21 14.4 26.7
    2023-01-22 15.9 26.7
    2023-01-23 16.7 28.6

----

Plot weather data
---------------------

| As an extension, the weather data is plotted below.

.. code-block:: python

    import json
    from urllib.request import urlopen
    import matplotlib.pyplot as plt

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max,temperature_2m_min&timezone=Australia%2FSydney"
    with urlopen(url) as response:
        source = response.read()
    data = json.loads(source)
    dates_list = data["daily"]["time"]
    max_list = data["daily"]["temperature_2m_max"]
    min_list = data["daily"]["temperature_2m_min"]

    xAxis = dates_list
    tmax = max_list
    tmin = min_list
    plt.grid(True)
    plt.xlabel('date')
    plt.ylabel('temperature')
    plt.title('Melbourne Temperature forecast Jan 2023')

    ## LINE GRAPH ##
    plt.plot(xAxis, tmax, color='red', marker='o', label = "Max Temp")
    plt.plot(xAxis, tmin, color='blue', marker='x', label = "Min Temp")

    # format dates so they are angled to fit
    plt.gcf().autofmt_xdate()
    plt.legend()
    plt.show()


.. image:: images/weather.png
    :scale: 60 %
    :align: center
    :alt: weather

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`json_API_examples.py <files/json_API_examples.py>`

| The examples below use a saved copy of a weather reply, so they work without the internet.
| The same code works on the live data from ``urlopen``.

Example 1: Exploring the reply
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    source = '''{"latitude": -37.75, "longitude": 145.0, "timezone": "Australia/Sydney",
      "daily_units": {"time": "iso8601", "temperature_2m_max": "°C", "temperature_2m_min": "°C"},
      "daily": {"time": ["2023-01-17", "2023-01-18", "2023-01-19", "2023-01-20"],
                "temperature_2m_max": [36.7, 24.7, 19.0, 22.3],
                "temperature_2m_min": [19.0, 14.6, 13.5, 13.0]}}'''

    data = json.loads(source)
    print(type(data))
    print(list(data.keys()))
    print(list(data["daily"].keys()))
    print(data["daily_units"]["temperature_2m_max"])

**Output:**

.. code-block:: text

    <class 'dict'>
    ['latitude', 'longitude', 'timezone', 'daily_units', 'daily']
    ['time', 'temperature_2m_max', 'temperature_2m_min']
    °C


Example 2: Statistics from the lists
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    source = '''{"daily": {"time": ["2023-01-17", "2023-01-18", "2023-01-19", "2023-01-20"],
                "temperature_2m_max": [36.7, 24.7, 19.0, 22.3],
                "temperature_2m_min": [19.0, 14.6, 13.5, 13.0]}}'''
    daily = json.loads(source)["daily"]

    maxes = daily["temperature_2m_max"]
    hottest = max(maxes)
    hottest_day = daily["time"][maxes.index(hottest)]

    print("Average max:", round(sum(maxes) / len(maxes), 1))
    print("Hottest:", hottest, "on", hottest_day)

**Output:**

.. code-block:: text

    Average max: 25.7
    Hottest: 36.7 on 2023-01-17


Example 3: A neat table with zip
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    source = '''{"daily": {"time": ["2023-01-17", "2023-01-18", "2023-01-19", "2023-01-20"],
                "temperature_2m_max": [36.7, 24.7, 19.0, 22.3],
                "temperature_2m_min": [19.0, 14.6, 13.5, 13.0]}}'''
    daily = json.loads(source)["daily"]

    print(f"{'Date':<12}{'Min':>6}{'Max':>6}{'Range':>7}")
    for day, low, high in zip(daily["time"], daily["temperature_2m_min"], daily["temperature_2m_max"]):
        print(f"{day:<12}{low:>6.1f}{high:>6.1f}{high - low:>7.1f}")

**Output:**

.. code-block:: text

    Date           Min   Max  Range
    2023-01-17    19.0  36.7   17.7
    2023-01-18    14.6  24.7   10.1
    2023-01-19    13.5  19.0    5.5
    2023-01-20    13.0  22.3    9.3


Example 4: Building the URL from a dictionary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| ``urlencode`` joins the parameters with ``&`` and makes special characters safe (``/`` becomes ``%2F``).

.. code-block:: python

    from urllib.parse import urlencode

    params = {
        "latitude": -27.47,
        "longitude": 153.03,
        "daily": "temperature_2m_max,temperature_2m_min",
        "timezone": "Australia/Brisbane",
    }
    url = "https://api.open-meteo.com/v1/forecast?" + urlencode(params)
    print(url)

**Output:**

.. code-block:: text

    https://api.open-meteo.com/v1/forecast?latitude=-27.47&longitude=153.03&daily=temperature_2m_max%2Ctemperature_2m_min&timezone=Australia%2FBrisbane


Example 5: Getting live data safely
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| This version checks for a missing internet connection instead of crashing.

.. code-block:: python

    import json
    from urllib.request import urlopen
    from urllib.error import URLError

    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max&timezone=Australia%2FSydney"
    try:
        with urlopen(url, timeout=10) as response:
            data = json.loads(response.read())
        print(data["daily"]["temperature_2m_max"])
    except URLError:
        print("Could not reach the weather service. Check the internet connection.")

Example 6: Saving the reply for testing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    data = {"daily": {"time": ["2023-01-17"], "temperature_2m_max": [36.7]}}

    with open("files/weather_saved.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    with open("files/weather_saved.json", encoding="utf-8") as f:
        again = json.load(f)
    print(again["daily"]["temperature_2m_max"][0])

**Output:**

.. code-block:: text

    36.7


.. admonition:: Common mistakes
    :class: warning

    - Using the wrong key name or case: ``data["Daily"]`` gives a ``KeyError``. Copy key names from the reply.
    - Forgetting a level: ``data["time"]`` instead of ``data["daily"]["time"]``.
    - Calling the API inside a loop many times. Download once and reuse the data.
    - Naming variables ``min`` and ``max``, which hides the built-in ``min()`` and ``max()`` functions.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    import json
    from urllib.request import @@urlopen@@

    with urlopen(url) as response:
        source = response.@@read@@()

    data = json.@@loads@@(source)
    dates = data["daily"][@@"time"@@]

.. fillin::

    data = {"daily": {"time": ["Mon", "Tue", "Wed"], "rain": [0.0, 5.2, 1.4]}}
    print(len(data["daily"]["time"]))        # @@3@@
    print(data["daily"]["time"][1])          # @@Tue@@
    print(max(data["daily"]["rain"]))        # @@5.2@@
    print(data["daily"]["rain"].index(1.4))  # @@2@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to print the rain for each day.
    :show-code:

    import @@json@@
    text = '{"daily": {"time": ["Mon", "Tue"], "rain": [0.0, 5.2]}}'
    data = json.@@loads@@(text)
    daily = data[@@"daily"@@]
    for day, mm in @@zip@@(daily["time"], daily["rain"]):
        print(day, mm, "mm")

Code ordering
~~~~~~~~~~~~~

**Example 1:** Download weather JSON and print the maximum temperatures.

.. ordering::

    import json
    from urllib.request import urlopen
    url = "https://api.open-meteo.com/v1/forecast?latitude=-37.81&longitude=144.96&daily=temperature_2m_max&timezone=Australia%2FSydney"
    with urlopen(url) as response:
        source = response.read()
    data = json.loads(source)
    print(data["daily"]["temperature_2m_max"])

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does an API usually return?

        [x] Data, often as JSON | Correct!
        [ ] A finished web page for people to read | Incorrect.
        [ ] A Python program | Incorrect.
        [ ] An image of a chart | Incorrect.


    .. multichoice::

        What type does ``response.read()`` return?

        [x] bytes | Correct! json.loads() can turn it into a dictionary.
        [ ] dict | Incorrect.
        [ ] list | Incorrect.
        [ ] int | Incorrect.


    .. multichoice::

        In ``https://api.site.com/data?city=Perth&days=3``, what are the query parameters?

        [x] city=Perth and days=3 | Correct! They come after the question mark.
        [ ] api.site.com | Incorrect. That is the domain.
        [ ] /data | Incorrect. That is the path.
        [ ] https | Incorrect. That is the protocol.


    .. multichoice::

        Which status code means the request worked?

        [x] 200 | Correct!
        [ ] 404 | Incorrect. 404 means not found.
        [ ] 500 | Incorrect. 500 means a server error.
        [ ] 0 | Incorrect.


    .. multichoice::

        Why is ``zip()`` useful with weather data?

        [x] It pairs up the date, min and max lists so they can be looped over together | Correct!
        [ ] It compresses the download | Incorrect.
        [ ] It sorts the temperatures | Incorrect.
        [ ] It converts JSON to a dictionary | Incorrect.


    .. multichoice::

        ``data["Daily"]`` gives a ``KeyError`` but ``data["daily"]`` works. Why?

        [x] Dictionary keys are case-sensitive | Correct!
        [ ] The internet connection dropped | Incorrect.
        [ ] JSON keys cannot have capitals | Incorrect.
        [ ] data is a list | Incorrect.


    .. multichoice::

        Which error should you catch when there is no internet connection?

        [x] URLError | Correct!
        [ ] KeyError | Incorrect.
        [ ] ValueError | Incorrect.
        [ ] IndexError | Incorrect.
