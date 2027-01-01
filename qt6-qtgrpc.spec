# Note on packaging .cmake files for plugins:
# Base Qt6${component}Config.cmake file includes all existing Qt6${component}_*Plugin.cmake
# files, which trigger check for presence of plugin module in filesystem.
# Thus, for plugins separated into subpackages, we package plugins .cmake file
# together with module, and the rest of .cmake files in appropriate -devel subpackage.
#
# TODO:
# - lipi bcond/BRs?
# - -doc/-doc-qch mess: make packages per library (then split qt6-doc and qt6-doc-qch) or per submodule (like in qt5)?
# - move files out of Qt6Qml/Qt6Qml-devel to packages they belong to
# - build qtopenapi component (BR: maven)
#
# Conditional build:
# -- build targets
%bcond_without	doc				# Documentation
# -- build system
%bcond_with	samurai				# use ninja instead of samurai

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

Summary:	Qt6 Grpc library
Summary(pl.UTF-8):	Biblioteka Qt6 Grpc
Name:		qt6-qtgrpc
Version:	6.12.1
Release:	0.1
License:	LGPL v3 or GPL v2 or GPL v3 or commercial
Group:		X11/Libraries
Source0:	https://download.qt.io/official_releases/qt/6.12/%{version}/submodules/qtgrpc-everywhere-src-%{version}.tar.xz
# Source0-md5:	072a163cd99b3314162b7aaaa8fc73fa
URL:		https://www.qt.io/
BuildRequires:	EGL-devel
BuildRequires:	GConf2-devel
BuildRequires:	OpenGL-devel
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
BuildRequires:	hunspell-devel
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
BuildRequires:	libjpeg-devel
BuildRequires:	libmng-devel
BuildRequires:	libpng-devel >= 2:1.6.0
BuildRequires:	libstdc++-devel >= 6:10
BuildRequires:	liburing-devel
BuildRequires:	libva-devel
BuildRequires:	libwebp-devel
BuildRequires:	libxcb-devel >= 1.12
BuildRequires:	libxml2-devel
BuildRequires:	minizip-devel
BuildRequires:	mtdev-devel
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
BuildRequires:	protobuf-c-devel
BuildRequires:	protobuf-devel
BuildRequires:	pulseaudio-devel
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-devel-tools
BuildRequires:	python3-html5lib
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	re2-devel >=  20230601
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.047
%{?with_samurai:BuildRequires:	samurai}
BuildRequires:	sed >= 4.0
BuildRequires:	snappy-devel
BuildRequires:	speech-dispatcher-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	wayland-devel >= 1.15
BuildRequires:	xcb-util-cursor-devel >= 0.1.1
BuildRequires:	xcb-util-devel >= 0.1.1
BuildRequires:	xcb-util-image-devel >= 0.3.9
BuildRequires:	xcb-util-keysyms-devel >= 0.3.9
BuildRequires:	xcb-util-renderutil-devel >= 0.3.9
BuildRequires:	xcb-util-wm-devel >= 0.3.9
BuildRequires:	xorg-lib-libICE-devel
BuildRequires:	xorg-lib-libSM-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
BuildRequires:	xorg-lib-libXi-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel
BuildRequires:	xorg-lib-libXrender-devel >= 0.6
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.9.0
BuildRequires:	xorg-lib-libxkbcommon-x11-devel >= 0.9.0
BuildRequires:	xz
BuildRequires:	zlib-devel >= 1.0.8
BuildRequires:	zstd-devel >= 1.3
BuildRequires:	Qt6Core-devel = %{version}
BuildRequires:	Qt6Gui-devel = %{version}
BuildRequires:	Qt6Network-devel = %{version}
BuildRequires:	Qt6Qml-devel = %{version}
BuildRequires:	Qt6Quick-devel = %{version}
BuildRequires:	Qt6Widgets-devel = %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt6 Grpc library for integration with gRPC services.

%description -l pl.UTF-8
Biblioteka Qt6 Grpc do integracji z serwisami gRPC.

%package -n Qt6Grpc
Summary:	Qt6 Grpc library
Summary(pl.UTF-8):	Biblioteka Qt6 Grpc
Group:		Libraries
Requires:	Qt6Core = %{version}
Requires:	Qt6Network = %{version}
Requires:	Qt6Protobuf = %{version}

%description -n Qt6Grpc
Qt6 Grpc library for integration with gRPC services.

%description -n Qt6Grpc -l pl.UTF-8
Biblioteka Qt6 Grpc do integracji z serwisami gRPC.

%package -n Qt6Grpc-devel
Summary:	Qt6 Grpc library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 Grpc - pliki programistyczne
Group:		Development/Libraries
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Grpc = %{version}

%description -n Qt6Grpc-devel
Qt6 Grpc library - development files.

%description -n Qt6Grpc-devel -l pl.UTF-8
Biblioteka Qt6 Grpc - pliki programistyczne.

%package -n Qt6Grpc-doc
Summary:	Qt6 Grpc documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Grpc w formacie HTML
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Grpc-doc
Qt6 Grpc (Grpc) documentation in HTML format.

%description -n Qt6Grpc-doc -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Grpc w formacie HTML.

%package -n Qt6Grpc-doc-qch
Summary:	Qt6 Grpc documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Grpc w formacie QCH
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Grpc-doc-qch
Qt6 Grpc documentation in QCH format.

%description -n Qt6Grpc-doc-qch -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Grpc w formacie QCH.

%package -n Qt6Grpc-examples
Summary:	Examples for Qt6 Grpc library
Summary(pl.UTF-8):	Przykłady do biblioteki Qt6 Grpc
Group:		X11/Development/Libraries
BuildArch:	noarch

%description -n Qt6Grpc-examples
Examples for Qt6 Grpc library.

%description -n Qt6Grpc-examples -l pl.UTF-8
Przykłady do biblioteki Qt6 Grpc.

%package -n Qt6Protobuf
Summary:	Qt6 Protobuf library
Summary(pl.UTF-8):	Biblioteka Qt6 Protobuf
Group:		X11/Libraries
Requires:	Qt6Core = %{version}

%description -n Qt6Protobuf
Qt6 Protobuf library provides integration with Protocol Buffers.

%description -n Qt6Protobuf -l pl.UTF-8
Biblioteka Qt6 Protobuf dostarcza integrację z Protocol Buffers.

%package -n Qt6Protobuf-devel
Summary:	Qt6 Protobuf library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 Protobuf - pliki programistyczne
Group:		Development/Libraries
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Protobuf = %{version}

%description -n Qt6Protobuf-devel
Qt6 Protobuf library - development files.

%description -n Qt6Protobuf-devel -l pl.UTF-8
Biblioteka Qt6 Protobuf - pliki programistyczne.

%package -n Qt6Protobuf-doc
Summary:	Qt6 Protobuf documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Protobuf w formacie HTML
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Protobuf-doc
Qt6 Protobuf (Protobuf) documentation in HTML format.

%description -n Qt6Protobuf-doc -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Protobuf w formacie HTML.

%package -n Qt6Protobuf-doc-qch
Summary:	Qt6 Protobuf documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Protobuf w formacie QCH
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Protobuf-doc-qch
Qt6 Protobuf documentation in QCH format.

%description -n Qt6Protobuf-doc-qch -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Protobuf w formacie QCH.

%prep
%setup -q -n qtgrpc-everywhere-src-%{version}

%build
# Make sure arg-less sub-invocations will follow our parallel build setting
export CMAKE_BUILD_PARALLEL_LEVEL="%__jobs"
%{?with_samurai:export SAMUFLAGS="%{_smp_mflags}"}
export VERBOSE=1
export CFLAGS="%{rpmcflags}"
export CXXFLAGS="%{rpmcxxflags}"
export LDFLAGS="%{rpmldflags}"

%cmake -B build \
	-GNinja \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	%{?with_samurai:-DCMAKE_MAKE_PROGRAM:FILEPATH=/usr/bin/samu} \
	-DCMAKE_INSTALL_PREFIX=%{_prefix} \
	-DINSTALL_ARCHDATADIR=%{qt6dir} \
	-DINSTALL_BINDIR=%{qt6dir}/bin \
	-DINSTALL_LIBDIR=%{_libdir} \
	-DINSTALL_LIBEXECDIR=%{qt6dir}/libexec \
	-DINSTALL_DATADIR=%{_datadir}/qt6 \
	-DINSTALL_DOCDIR=%{_docdir}/qt6-doc \
	-DINSTALL_INCLUDEDIR=%{_includedir}/qt6 \
	-DINSTALL_EXAMPLESDIR=%{_examplesdir}/qt6 \
	-DINSTALL_MKSPECSDIR=%{qt6dir}/mkspecs \
	-DINSTALL_PLUGINSDIR=%{qt6dir}/plugins \
	-DINSTALL_QMLDIR=%{qt6dir}/qml \
	-DINSTALL_SYSCONFDIR=%{_sysconfdir}/qt6 \
	-DINSTALL_TRANSLATIONSDIR=%{_datadir}/qt6/translations \
	%{?with_samurai:-DNinja_EXECUTABLE:FILEPATH=/usr/bin/samu} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_GENERATE_SBOM:BOOL=OFF

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs
%endif

# kill unnecessary -L%{_libdir} from *.prl, *.pc
%{__sed} -i -e "s,-L%{_libdir} \?,,g" \
	$RPM_BUILD_ROOT%{_libdir}/*.prl \
	$RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc

mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}/

%clean
rm -rf $RPM_BUILD_ROOT

%post	-n Qt6Grpc -p /sbin/ldconfig
%postun	-n Qt6Grpc -p /sbin/ldconfig

%post	-n Qt6Protobuf -p /sbin/ldconfig
%postun	-n Qt6Protobuf -p /sbin/ldconfig

%files -n Qt6Grpc
%defattr(644,root,root,755)
%{_libdir}/libQt6Grpc.so.*.*.*
%ghost %{_libdir}/libQt6Grpc.so.6
%{_libdir}/libQt6GrpcQuick.so.*.*.*
%ghost %{_libdir}/libQt6GrpcQuick.so.6
%dir %{qt6dir}/qml/QtGrpc
%{qt6dir}/qml/QtGrpc/libgrpcquickplugin.so
%{qt6dir}/qml/QtGrpc/plugins.qmltypes
%{qt6dir}/qml/QtGrpc/qmldir

%files -n Qt6Grpc-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Grpc.so
%{_libdir}/libQt6GrpcQuick.so
%{_libdir}/libQt6Grpc.prl
%{_libdir}/libQt6GrpcQuick.prl
%{_includedir}/qt6/QtGrpc
%{_includedir}/qt6/QtGrpcQuick
%{_libdir}/cmake/Qt6BuildInternals/StandaloneTests/QtGrpcTestsConfig.cmake
%{_libdir}/cmake/Qt6Grpc
%{_libdir}/cmake/Qt6GrpcPrivate
%{_libdir}/cmake/Qt6GrpcQuick
%{_libdir}/cmake/Qt6GrpcQuickPrivate
%{_libdir}/cmake/Qt6GrpcTools
%{_libdir}/cmake/Qt6ProtobufTools
%attr(755,root,root) %{qt6dir}/libexec/qtgrpcgen
%attr(755,root,root) %{qt6dir}/libexec/qtprotobufgen
%{qt6dir}/metatypes/qt6grpc_metatypes.json
%{qt6dir}/metatypes/qt6grpcquick_metatypes.json
%{_pkgconfigdir}/Qt6Grpc.pc
%{_pkgconfigdir}/Qt6GrpcQuick.pc
%{qt6dir}/mkspecs/modules/qt_lib_grpc.pri
%{qt6dir}/mkspecs/modules/qt_lib_grpc_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_grpcquick.pri
%{qt6dir}/mkspecs/modules/qt_lib_grpcquick_private.pri
%{qt6dir}/modules/Grpc.json
%{qt6dir}/modules/GrpcQuick.json

%if %{with doc}
%files -n Qt6Grpc-doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtgrpc

%files -n Qt6Grpc-doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtgrpc.qch
%endif

%files -n Qt6Grpc-examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}

%files -n Qt6Protobuf
%defattr(644,root,root,755)
%{_libdir}/libQt6Protobuf.so.*.*.*
%ghost %{_libdir}/libQt6Protobuf.so.6
%{_libdir}/libQt6ProtobufQuick.so.*.*.*
%ghost %{_libdir}/libQt6ProtobufQuick.so.6
%{_libdir}/libQt6ProtobufQtCoreTypes.so.*.*.*
%ghost %{_libdir}/libQt6ProtobufQtCoreTypes.so.6
%{_libdir}/libQt6ProtobufQtGuiTypes.so.*.*.*
%ghost %{_libdir}/libQt6ProtobufQtGuiTypes.so.6
%{_libdir}/libQt6ProtobufWellKnownTypes.so.*.*.*
%ghost %{_libdir}/libQt6ProtobufWellKnownTypes.so.6
%dir %{qt6dir}/qml/QtProtobuf
%{qt6dir}/qml/QtProtobuf/libprotobufquickplugin.so
%{qt6dir}/qml/QtProtobuf/plugins.qmltypes
%{qt6dir}/qml/QtProtobuf/qmldir

%files -n Qt6Protobuf-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Protobuf.so
%{_libdir}/libQt6ProtobufQuick.so
%{_libdir}/libQt6ProtobufQtCoreTypes.so
%{_libdir}/libQt6ProtobufQtGuiTypes.so
%{_libdir}/libQt6ProtobufWellKnownTypes.so
%{_libdir}/libQt6Protobuf.prl
%{_libdir}/libQt6ProtobufQuick.prl
%{_libdir}/libQt6ProtobufQtCoreTypes.prl
%{_libdir}/libQt6ProtobufQtGuiTypes.prl
%{_libdir}/libQt6ProtobufWellKnownTypes.prl
%{_includedir}/qt6/QtProtobuf
%{_includedir}/qt6/QtProtobufQuick
%{_includedir}/qt6/QtProtobufQtCoreTypes
%{_includedir}/qt6/QtProtobufQtGuiTypes
%{_includedir}/qt6/QtProtobufWellKnownTypes
%{_libdir}/cmake/Qt6Protobuf
%{_libdir}/cmake/Qt6ProtobufPrivate
%{_libdir}/cmake/Qt6ProtobufQuick
%{_libdir}/cmake/Qt6ProtobufQuickPrivate
%{_libdir}/cmake/Qt6ProtobufQtCoreTypes
%{_libdir}/cmake/Qt6ProtobufQtCoreTypesPrivate
%{_libdir}/cmake/Qt6ProtobufQtGuiTypes
%{_libdir}/cmake/Qt6ProtobufQtGuiTypesPrivate
%{_libdir}/cmake/Qt6ProtobufWellKnownTypes
%{_libdir}/cmake/Qt6ProtobufWellKnownTypesPrivate
%{_libdir}/cmake/Qt6/FindWrapProtoc.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6grpcquickplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6protobufquickplugin*.cmake
%{qt6dir}/metatypes/qt6protobuf_metatypes.json
%{qt6dir}/metatypes/qt6protobufquick_metatypes.json
%{qt6dir}/metatypes/qt6protobufqtcoretypes_metatypes.json
%{qt6dir}/metatypes/qt6protobufqtguitypes_metatypes.json
%{qt6dir}/metatypes/qt6protobufwellknowntypes_metatypes.json
%{_pkgconfigdir}/Qt6Protobuf.pc
%{_pkgconfigdir}/Qt6ProtobufQuick.pc
%{_pkgconfigdir}/Qt6ProtobufQtCoreTypes.pc
%{_pkgconfigdir}/Qt6ProtobufQtGuiTypes.pc
%{_pkgconfigdir}/Qt6ProtobufWellKnownTypes.pc
%{qt6dir}/mkspecs/modules/qt_lib_protobuf.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobuf_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufquick.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufquick_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufqtcoretypes.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufqtcoretypes_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufqtguitypes.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufqtguitypes_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufwellknowntypes.pri
%{qt6dir}/mkspecs/modules/qt_lib_protobufwellknowntypes_private.pri
%{qt6dir}/modules/Protobuf.json
%{qt6dir}/modules/ProtobufQuick.json
%{qt6dir}/modules/ProtobufQtCoreTypes.json
%{qt6dir}/modules/ProtobufQtGuiTypes.json
%{qt6dir}/modules/ProtobufWellKnownTypes.json

%if %{with doc}
%files -n Qt6Protobuf-doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtprotobuf

%files -n Qt6Protobuf-doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtprotobuf.qch
%endif
