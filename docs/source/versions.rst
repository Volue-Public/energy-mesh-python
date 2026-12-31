Versions
--------

Depending on the Mesh Server version you intend to communicate with a compatible version of Mesh Python SDK is needed.
For detailed compatibility information, refer to the
`compatibility matrix <https://docs.volue.com/optimisation-and-planning/smart-power/mesh/installation/mesh-service-installation-guide#mesh-python-sdk-compatibility-matrix>`_.


Python version support policy
*****************************

Mesh Python SDK supports the Python versions that are actively maintained,
see the `Python versions overview <https://devguide.python.org/versions/>`_.

- Support for a new Python version is added once all the Mesh Python SDK
  dependencies are available for it and the Mesh Python SDK test suite passes
  on it.
- Support for a Python version is dropped once it reaches its end of life.
  Whenever possible the drop is announced in the release preceding the one
  that removes the support.
- There is no upper bound on the Python version in the package requirements,
  so newer Python versions are not blocked from installing. However, only the
  Python versions listed for a given release below are tested and officially
  supported.


Mesh Python SDK version 1.20.0-dev
**********************************

This is the current master version.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.21.0 **(may change)**
- Python [3.11, 3.12, 3.13, 3.14, 3.15] **(may change)**

New features
~~~~~~~~~~~~~~~~~~

- TBA

Changes
~~~~~~~~~~~~~~~~~~

- TBA

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python


`Mesh Python SDK version 1.19.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.19.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.21.0
- Python [3.11, 3.12, 3.13, 3.14, 3.15]

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Installation failing with `grpcio-tools` 1.86.0 or newer. :pull:`669`

  See the FAQ section:
  :ref:`I get a ModuleNotFoundError: No module named 'setuptools' when installing volue.mesh <faq_setuptools_build_error>`.

- Minimum required versions of `grpcio` and `protobuf` are now 1.84.2 and
  7.35.1. :pull:`672`

  See :ref:`Dependency pinning strategy`.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.19.0


`Mesh Python SDK version 1.18.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.18.0>`_
***********************************************************************************************************

.. warning::
    Installation of this and all older Mesh Python SDK versions may fail with
    `grpcio-tools` 1.86.0 or newer. Check the FAQ section:
    :ref:`I get a ModuleNotFoundError: No module named 'setuptools' when installing volue.mesh <faq_setuptools_build_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.21.0
- Python [3.11, 3.12, 3.13, 3.14, 3.15]

.. warning::
    Python 3.10 is no longer supported.

New features
~~~~~~~~~~~~~~~~~~

- Support for Python 3.15 :pull:`658`

Changes
~~~~~~~~~~~~~~~~~~

- The upper bound on the Python version has been removed from the package
  requirements. Installing Mesh Python SDK on a Python version newer than the
  ones listed above is no longer blocked, but only the listed versions are
  tested and officially supported. :pull:`658`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.18.0


`Mesh Python SDK version 1.17.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.17.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.21.0
- Python [3.10, 3.11, 3.12, 3.13, 3.14]

Changes
~~~~~~~~~~~~~~~~~~

- **Breaking change:** The default value of the ``timezone`` argument in
  :py:meth:`~volue.mesh.calc.transform.TransformFunctions.transform` has
  been changed from ``UTC`` to ``None``. Code that relied on the previous
  ``UTC`` default without passing the argument explicitly must now explicitly pass
  ``timezone=Timezone.UTC``. :pull:`636`
- **Breaking change:** The ``return_datasets`` argument has been removed from
  :py:meth:`~volue.mesh._base_session.Session.run_simulation` and
  :py:meth:`~volue.mesh._base_session.Session.run_inflow_calculation`, and the
  ``HydSimDataset`` class has been removed. :issue:`646`
  HydSim now records runs on the HydSim server, so Mesh no longer returns
  datasets to the client.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.17.0


`Mesh Python SDK version 1.16.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.16.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.21.0
- Python [3.10, 3.11, 3.12, 3.13, 3.14]

.. warning::
    For Mesh Python SDK 1.16.0 and older versions, the ``return_datasets`` from
    :py:meth:`~volue.mesh._base_session.Session.run_simulation` and
    :py:meth:`~volue.mesh._base_session.Session.run_inflow_calculation` will be
    ignored and no dataset will be returned on Mesh server 2.23 and later.

New features
~~~~~~~~~~~~~~~~~~

- Added support for zoned series. :issue:`587`
- Added support for `MIN`, `MIN5` and `MIN10` resolutions. :pull:`617`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.16.0


`Mesh Python SDK version 1.15.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.15.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.20.1
- Python [3.10, 3.11, 3.12, 3.13, 3.14]

New features
~~~~~~~~~~~~~~~~~~

- Support for Python 3.14 :issue:`598`
- Added new optional fields to the availability events API for setting user identity and event creation time. :issue:`590`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.15.0


`Mesh Python SDK version 1.14.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.14.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.18
- Python [3.10, 3.11, 3.12, 3.13]

.. warning::
    Python 3.9 is no longer supported.

New features
~~~~~~~~~~~~~~~~~~

- Support for updating time series attribute definitions. :issue:`573`
  It allows modifications of template calculation expressions.

- Mesh version compatibility mechanism.
  See documentation :ref:`Version compatibility` for more information. :pull:`583`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.14.0


`Mesh Python SDK version 1.13.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.13.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.18
- Python [3.9, 3.10, 3.11, 3.12, 3.13]

New features
~~~~~~~~~~~~~~~~~~

- Support for availability events.
  See :doc:`mesh_availability` for more information. :issue:`523`

- Support for Python 3.13 :pull:`558`

.. warning::
    Python 3.9 support will dropped in the next Mesh Python SDK release.

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Async `delete_object` was missing an `await` on an internal async call. :pull:`551`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.13.0


`Mesh Python SDK version 1.12.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.12.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.17
- Python [3.9, 3.10, 3.11, 3.12]

Changes
~~~~~~~~~~~~~~~~~~

- Support for new way of sending empty time series. :pull:`538`

  **This introduces breaking change for use cases with reading time series with
  no points.**

  Starting from Mesh 2.17 when an empty time series is read (e.g.: break point
  time series with no values), instead of raising an `ValueError` with message
  `No data in time series reply for the given interval`, we will now return
  `volue.mesh.Timeseries` instance with an empty Arrow table and start/end
  timestamps set to `None`. Other time series metadata like resolution will be
  set as usual.

- Support for *undefined* time series resolution. :pull:`535`
- Do not include tests and examples in the `volue.mesh` package. :pull:`529`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.12.0


`Mesh Python SDK version 1.11.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.11.0>`_
***********************************************************************************************************

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.15
- Python [3.9, 3.10, 3.11, 3.12]

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Broken installation of volue.mesh package via pip. :issue:`526`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.11.0


`Mesh Python SDK version 1.10.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.10.0>`_
***********************************************************************************************************

.. warning::
    Due to :issue:`526` it is recommended to use
    `Mesh Python SDK version 1.11.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.11.0>`_ instead.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.15
- Python [3.9, 3.10, 3.11, 3.12]

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Processing time series objects with unknown curve types. :issue:`519`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.10.0


`Mesh Python SDK version 1.9.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.9.0>`_
*********************************************************************************************************

.. warning::
    Due to :issue:`526` it is recommended to use
    `Mesh Python SDK version 1.11.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.11.0>`_ instead.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version >= 2.15
- Python [3.9, 3.10, 3.11, 3.12]

New features
~~~~~~~~~~~~~~~~~~

- Support for updating versioned one-to-many link relations. :pull:`476`

  See `update_versioned_one_to_many_link_relation_attribute`.

- Configurable gRPC inbound message size. :issue:`421`

  See :ref:`mesh_client:gRPC communication`.

- Support for creating physical time series. :issue:`383`

  See `create_physical_timeseries`.

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Example with searching calculation expressions. :pull:`508`
- Changes for Mesh server 2.15 gRPC interface compatibility. :issue:`470`

  It introduces breaking API change: `update_versioned_link_relation_attribute`
  is renamed to `update_versioned_one_to_one_link_relation_attribute`.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.9.0


`Mesh Python SDK version 1.8.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.8.0>`_
*********************************************************************************************************

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.14]
- Python [3.9, 3.10, 3.11, 3.12]

New features
~~~~~~~~~~~~~~~~~~

- It's now possible to specify the resolution of a hydro simulation or inflow
  calculation using the optional `resolution` argument to `run_simulation` and
  `run_inflow_calculation`. See :doc:`hydsim` for more information.

Changes
~~~~~~~~~~~~~~~~~~

- Changes for Mesh server 2.14 gRPC interface compatibility. :issue:`464`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.8.0


`Mesh Python SDK version 1.7.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.7.0>`_
*********************************************************************************************************

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.13]
- Python [3.9, 3.10, 3.11, 3.12]

New features
~~~~~~~~~~~~~~~~~~

- It's now possible to get Marginal Cost input files from Mesh using the new
  `get_mc_file` method. See :doc:`hydsim` for more information.
- `run_simulation`, `run_inflow_calculation` and `get_mc_file` now includes log
  messages from the server in the response. See :doc:`hydsim` for more information.
- It's now possible to specify which scenario to run when using `run_simulation`.
  See :doc:`hydsim` for more information.

Changes
~~~~~~~~~~~~~~~~~~

- Handle MIN30 resolution. :pull:`431`
- Changes for Mesh server 2.13 gRPC interface compatibility. (:pull:`427`,
  :pull:`430`, :pull:`433`, :issue:`384`, :issue:`385`, :issue:`405`, :issue:`423`)

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.7.0


`Mesh Python SDK version 1.6.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.6.0>`_
*********************************************************************************************************

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.12]
- Python [3.9, 3.10, 3.11, 3.12]

New features
~~~~~~~~~~~~~~~~~~

- Support for Python 3.12 :pull:`413`

.. warning::
    Python 3.8 is no longer supported.

Changes
~~~~~~~~~~~~~~~~~~

- Add example and documentation on removing time series points using `write_timeseries_points`. :pull:`422`
- Add example with searching calculation expressions. :pull:`418`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.6.0


`Mesh Python SDK version 1.5.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.5.0>`_
*********************************************************************************************************

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.12]
- Python [3.8, 3.9, 3.10, 3.11]

New features
~~~~~~~~~~~~~~~~~~

- Experimental support for running hydro simulations and inflow calculations on the Mesh Server.
  See :doc:`hydsim`.

Changes
~~~~~~~~~~~~~~~~~~

- Use prebuilt `winkerberos` wheel for Python 3.11 :issue:`378`

.. warning::
    Python 3.8 support will dropped in the next Mesh Python SDK release.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python@v1.5.0


`Mesh Python SDK version 1.4.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.4.0>`_
*********************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.10, 2.11]
- Python [3.8, 3.9, 3.10, 3.11]

New features
~~~~~~~~~~~~~~~~~~

- Implement automatic session lifetime extension :pull:`368`
- Implement functionality to get model names :issue:`356`

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Handling simple attributes without any values. :pull:`364`
- Versions must be sorted in update_rating_curve_versions :pull:`358`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@v1.4.0

.. warning::
    For Python 3.11 on Windows do not use Git BASH for installing Mesh Python
    SDK. You may get an error when building `wheel` for `winkerberos` which is
    one of Mesh Python SDK dependencies.

    For Python 3.11 on Windows make sure you have Microsoft Visual C++ 14.0 or greater installed.
    Get it with `Microsoft C++ Build Tools <https://visualstudio.microsoft.com/visual-cpp-build-tools/>`_.


`Mesh Python SDK version 1.3.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.3.0>`_
*********************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.9]
- Python [3.8, 3.9, 3.10, 3.11]

New features
~~~~~~~~~~~~~~~~~~

- Support for Python 3.11 :pull:`359`

.. warning::
    Python 3.7.1 is no longer supported.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@v1.3.0

.. warning::
    For Python 3.11 on Windows do not use Git BASH for installing Mesh Python
    SDK. You may get an error when building `wheel` for `winkerberos` which is
    one of Mesh Python SDK dependencies.

    For Python 3.11 on Windows make sure you have Microsoft Visual C++ 14.0 or greater installed.
    Get it with `Microsoft C++ Build Tools <https://visualstudio.microsoft.com/visual-cpp-build-tools/>`_.


`Mesh Python SDK version 1.2.1 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.2.1>`_
*********************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.9]
- Python [3.7.1, 3.8, 3.9, 3.10]

New features
~~~~~~~~~~~~~~~~~~

- Connection using external access token (e.g.: OAuth JWT access token) (:pull:`347` and :pull:`349`)

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Parsing root objects. :pull:`354`

.. warning::
    Python 3.7.1 support will dropped in the next Mesh Python SDK release.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@v1.2.1


`Mesh Python SDK version 1.1.1 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.1.1>`_
*********************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.6.1, 2.7, 2.8]
- Python [3.7.1, 3.8, 3.9, 3.10]
- Tested with Mesh server version 2.6.1.8

New features
~~~~~~~~~~~~~~~~~~

- Support for Python 3.10 :pull:`93`

Changes
~~~~~~~~~~~~~~~~~~

- **Fixed:** Reading empty time series attributes :issue:`346`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@v1.1.1


`Mesh Python SDK version 1.0.0 <https://github.com/Volue-Public/energy-mesh-python/releases/tag/v1.0.0>`_
*********************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.6.1, 2.7, 2.8]
- Python [3.7.1, 3.8, 3.9]
- Tested with Mesh server version 2.6.1.8

New features
~~~~~~~~~~~~~~~~~~

- Implement XY sets. :issue:`230`
- Implement link relations. :issue:`229`
- Implement RatingCurve attribute. :issue:`228`

Changes
~~~~~~~~~~~~~~~~~~

- **Enhancement:** Add example with traversing a model using the relation attributes. :issue:`309`
- **Enhancement:** Support for instances of *Object* and *AttributeBase* as *target* for session methods. :issue:`267`
- **Enhancement:** Unify arguments of all session methods. :issue:`266`
- **Enhancement:** Ownership relation attribute improvements. PR :pull:`296`
- **Enhancement:** Improve examples for reading and writing time series. PR :pull:`293`
- **Enhancement:** Extend time series point flags. PR :pull:`272`
- **Fixed:** Attributes with empty values are instantiated as *AttributeBase*. :issue:`306`
- **Fixed:** Fix argument typing hints in *calc* module. PR :pull:`286`
- **Fixed:** Fix async *search_for_objects*. PR :pull:`281`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@v1.0.0


`Mesh Python SDK version 0.0.4 (alpha) <https://github.com/Volue-Public/energy-mesh-python/releases/tag/Mesh_v2.5>`_
*************************************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.5, 2.6.0]
- Python [3.7.1, 3.8, 3.9]
- Tested with Mesh server version 2.5.0.14

New features
~~~~~~~~~~~~~~~~~~

- Sum function for single time series. :issue:`161`
- Read of virtual time series in SmG. :issue:`153`
- Logging and audit trail. :issue:`156`
- Read and write of objects in the physical Mesh model. :issue:`151`
- Implement RPCs for handling attributes. :issue:`203`

Changes
~~~~~~~~~~~~~~~~~~

- **Enhancement:** Separate forecasting and history functions. :issue:`113`
- **Enhancement:** Readable error for reply with no time series data. :issue:`164`
- **Enhancement:** Expose transformation functions the same way other calc functions are exposed. :issue:`157`
- **Fixed:** Dependencies not set correctly :issue:`178`
- **Fixed:** Inconsistent handling of timestamps in time series data point update. :issue:`183`

Known issues
~~~~~~~~~~~~~~~~~~

- Lacking support to read and write XYZ attributes and link relations.

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@Mesh_v2.5


`Mesh Python SDK version 0.0.3 (alpha) <https://github.com/Volue-Public/energy-mesh-python/releases/tag/Mesh_v2.3>`_
*************************************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.3, 2.4]
- Python [3.7.1, 3.8, 3.9]
- Tested with Mesh server version 2.3.0.12

New features
~~~~~~~~~~~~~~~~~~

- Read transformed time series. :issue:`100`
- Read historical time series. :issue:`101`, :issue:`102`

Changes
~~~~~~~~~~~~~~~~~~

- **Enhancement:** Adding more usecases. :issue:`109`
- **Enhancement:** Proto files reorganized. :issue:`133`
- **Enhancement:** Various documentation updates. :issue:`138`, :issue:`134`
- **Enhancement:** "Expose TLS credential settings" :issue:`135`
- **Fixed:** "read_timeseries_points(...) returns either a List[Timeseries] or just Timeseries" :issue:`125`
- **Fixed:** "update_timeseries_resource_info(...) is not working as intended" :issue:`116`
- **Fixed:** "Writing to a time series does not behave as expected" :issue:`115`
- **Fixed:** "get_timeseries_attribute(...) won't accept GUIDs from Nimbus" :issue:`120`
- **Fixed:** "Visual bug when displaying results for use cases" :issue:`122`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@Mesh_v2.3



`Mesh Python SDK version 0.0.2 (alpha) <https://github.com/Volue-Public/energy-mesh-python/releases/tag/Mesh_v2.2>`_
*************************************************************************************************************************

------------

.. warning::
    Affected by :issue:`526`. Check the FAQ section:
    :ref:`I get an ImportError: cannot import name 'auth_pb2' from 'volue.mesh.proto.auth.v1alpha' <faq_proto_import_error>`.

Compatible with
~~~~~~~~~~~~~~~~~~

- Mesh server version [2.2]
- Python [3.7.1, 3.8, 3.9]
- Tested with Mesh server version 2.2.0.9

New features
~~~~~~~~~~~~~~~~~~

- Authenticate with Mesh using the Kerberos protocol towards Active Directory.
- Create and/or connect to a session on a running Mesh server using both secure and insecure connection.
- Read and write time series points using full name, GUID or timskey.
- Get and update metadata about physical Oracle time series.
- Get and update metadata about time series objects connected in the Mesh model.
- Search for time series objects in the Mesh model using the model, a query and either a start path or start guid.
- Rollback and/or commit changes made to a Mesh session.
- Documentation, guides and examples.
- Automatic testing.

Changes
~~~~~~~~~~~~~~~~~~

- First alpha version.

Known issues
~~~~~~~~~~~~~~~~~~

- **Critical**: "update_timeseries_resource_info(...) is not working as intended" :issue:`116`
- **Major/Minor:** "Writing to a time series does not behave as expected" :issue:`115`
- **Major:** "get_timeseries_attribute(...) won't accept GUIDs from Nimbus" :issue:`120`
- **Minor:** "Visual bug when displaying results for use cases" :issue:`122`

Install instructions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See instructions at :ref:`Setup for users` and use the following:

.. code-block:: bash

    python -m pip install --force-reinstall git+https://github.com/Volue-Public/energy-mesh-python@Mesh_v2.2
