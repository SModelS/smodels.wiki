# Tests:
* Run smodels tests
* Run binder notebooks

# Database:
* Fix database
* Merge database:develop to master
* Tag smodels-database:master
* Produce database tarball (smodels-utils/distribution/createTarballs.py)
* Update smodels-database-release
* Publish pickle files with and without fastlim (smodels-utils/bin/publishDatabasePickle.py)

# SModelS:
* Update version file
* Update release note (release date)
* Merge smodels develop to master
* Run tests in master
* Tag smodels:master
* Web pages:
* Create github pre-release for smodels
* Check smodels pre-release (download tarball from github)
* Create github pre-release for smodels-database-release
* Check smodels-database pre-release (download tarball)
* Promote pre-release -> release (smodels and smodels-database-release)
* Update main wiki page
* Update Python Index (WW)
* Clean up URL server (removed beta database releases)
