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
# -- features
%bcond_without	cups				# CUPS printing support
%bcond_with	directfb			# DirectFB platform support
%bcond_without	egl				# EGL (EGLFS, minimal EGL) platform support
%bcond_with	fbx				# Autodesk FBX SDK support (proprietary)
%bcond_without	gtk				# GTK+ theme integration
%bcond_without	kerberos5			# KRB5 GSSAPI Support
%bcond_without	kms				# KMS platform support
%bcond_without	libinput			# libinput support
%bcond_with	opengl_desktop			# Use "desktop" OpenGL API
%bcond_without	openxr				# XR devices support
%bcond_with	gles				# Use OpenGL ES API
%bcond_without	pch				# pch (pre-compiled headers) in qmake
%bcond_without	statx				# build without statx()
%bcond_with	systemd				# logging to journald
%bcond_without	tslib				# tslib support
# -- databases
%bcond_without	mysql				# MySQL plugin
%bcond_without	odbc				# unixODBC plugin
%bcond_without	pgsql				# PostgreSQL plugin
%bcond_without	sqlite3				# SQLite3 plugin
%bcond_without	ibase				# ibase (InterBase/Firebird) plugin
%bcond_with	ibmdb2				# IBM DB2 support
%bcond_with	oci				# OCI (Oracle) support
# -- SIMD CPU instructions
%bcond_with	sse2				# use SSE2 instructions
%bcond_with	sse3				# use SSE3 instructions (since: Intel middle Pentium4, AMD Athlon64)
%bcond_with	ssse3				# use SSSE3 instructions (Intel since Core2, Via Nano)
%bcond_with	sse41				# use SSE4.1 instructions (Intel since middle Core2)
%bcond_with	sse42				# use SSE4.2 instructions (the same)
%bcond_with	avx				# use AVX instructions (Intel since Sandy Bridge, AMD since Bulldozer)
%bcond_with	avx2				# use AVX2 instructions (Intel since Haswell)
# -- build system
%bcond_with	samurai				# use ninja instead of samurai
%bcond_with	bootstrap			# bootstrap build

%ifnarch %{ix86} %{x8664} x32 sparc sparcv9 alpha ppc
%undefine	with_ibase
%endif
%ifarch	athlon
%define		with_3dnow	1
%endif
%ifarch athlon pentium3 pentium4 %{x8664} x32
%define		with_mmx	1
%endif
%ifarch pentium4 %{x8664} x32
%define		with_sse2	1
%endif
# QTBUG-36129
%ifnarch %{arm} aarch64
%define		with_red_reloc	1
%endif
%ifarch %{x86_with_sse} %{arm_with_neon}
%define		with_simd	1
%endif
%define		specflags	%{!?with_simd:-DDISABLE_SIMD -DPFFFT_SIMD_DISABLE}

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

%define		icu_abi		78
%define		next_icu_abi	%(echo $((%{icu_abi} + 1)))

%if %{without opengl_desktop} && %{without gles}
%ifarch %{arm} aarch64
%define		with_gles		1
%else
%define		with_opengl_desktop	1
%endif
%endif

%ifarch %{x8664} aarch64 armv7hl armv7hnl pentium4
%define		with_qml_jit	1
%endif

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
%{?with_directfb:BuildRequires:	DirectFB-devel}
BuildRequires:	EGL-devel
%{?with_ibase:BuildRequires:	Firebird-devel}
BuildRequires:	GConf2-devel
%if %{with kms}
BuildRequires:	Mesa-libgbm-devel
%endif
BuildRequires:	OpenGL-devel
%if %{with kms} || %{with gles}
BuildRequires:	OpenGLESv2-devel
%endif
%{?with_gles:BuildRequires:	OpenGLESv3-devel}
%{?with_openxr:BuildRequires:	OpenXR-devel >= 1.0.29}
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
%{?with_cups:BuildRequires:	cups-devel >= 1.4}
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
%{?with_fbx:BuildRequires:	fbxsdk-devel}
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
%{?with_pch:BuildRequires:	gcc >= 5:4.0}
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
%{?with_gtk:BuildRequires:	gtk+3-devel >= 3.6}
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
%{?with_kerberos5:BuildRequires:	heimdal-devel}
BuildRequires:	hunspell-devel
%{?with_ibmdb2:BuildRequires:	ibm-db2-clidriver-devel}
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
%if %{with kms}
BuildRequires:	libdrm-devel
%endif
# see dependency on libicu version below
BuildRequires:	libicu-devel < %{next_icu_abi}
BuildRequires:	libicu-devel >= %{icu_abi}
%{?with_libinput:BuildRequires:	libinput-devel}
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
%{?with_mysql:BuildRequires:	mysql-devel}
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
%{?with_oci:BuildRequires:	oracle-instantclient-devel}
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
%{?with_pgsql:BuildRequires:	postgresql-devel}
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
%{?with_sqlite3:BuildRequires:	sqlite3-devel}
%{?with_systemd:BuildRequires:	systemd-devel}
BuildRequires:	tar >= 1:1.22
%{?with_tslib:BuildRequires:	tslib-devel}
BuildRequires:	udev-devel
%{?with_odbc:BuildRequires:	unixODBC-devel >= 2.3.0}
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
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_enable_debug_packages	0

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
	%{?with_ibmdb2:-DDB2_INCLUDE_DIR=%{_libdir}/clidriver/include} \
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
	%{?with_oci:-DOracle_INCLUDE_DIR=%{_includedir}/oracle/client} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_FEATURE_accessibility=ON \
	-DQT_FEATURE_avx2=%{__ON_OFF avx2} \
	-DQT_FEATURE_avx=%{__ON_OFF avx} \
	-DQT_FEATURE_cups=%{__ON_OFF cups} \
	-DQT_FEATURE_dbus_linked=ON \
	-DQT_FEATURE_directfb=%{__ON_OFF directfb} \
	-DQT_FEATURE_eglfs=%{__ON_OFF egl} \
	-DQT_FEATURE_enable_new_dtags=ON \
	-DQT_FEATURE_fontconfig=ON \
	-DQT_FEATURE_glib=ON \
	-DQT_FEATURE_gtk3=%{__ON_OFF gtk} \
	-DQT_FEATURE_icu=ON \
	-DQT_FEATURE_journald=%{__ON_OFF systemd} \
	-DQT_FEATURE_kms=%{__ON_OFF kms} \
	-DQT_FEATURE_libinput=%{__ON_OFF libinput} \
	-DQT_FEATURE_opengl_desktop=%{__ON_OFF opengl_desktop} \
	-DQT_FEATURE_opengles2=%{__ON_OFF gles} \
	-DQT_FEATURE_openssl_linked=ON \
	-DQT_FEATURE_qml_jit=%{__ON_OFF qml_jit} \
	-DQT_FEATURE_quick3dxr_openxr=%{__ON_OFF openxr} \
	-DQT_FEATURE_reduce_relocations=%{__ON_OFF red_reloc} \
	-DQT_FEATURE_relocatable=OFF \
	-DQT_FEATURE_rpath=OFF \
	-DQT_FEATURE_separate_debug_info=OFF \
	-DQT_FEATURE_sql_db2=%{__ON_OFF ibmdb2} \
	-DQT_FEATURE_sql_ibase=%{__ON_OFF ibase} \
	-DQT_FEATURE_sql_mysql=%{__ON_OFF mysql} \
	-DQT_FEATURE_sql_oci=%{__ON_OFF oci} \
	-DQT_FEATURE_sql_odbc=%{__ON_OFF odbc} \
	-DQT_FEATURE_sql_psql=%{__ON_OFF pgsql} \
	-DQT_FEATURE_sql_sqlite=%{__ON_OFF sqlite3} \
	-DQT_FEATURE_sse2=%{__ON_OFF sse2} \
	-DQT_FEATURE_sse3=%{__ON_OFF sse3} \
	-DQT_FEATURE_sse4_1=%{__ON_OFF sse41} \
	-DQT_FEATURE_sse4_2=%{__ON_OFF sse42} \
	-DQT_FEATURE_ssse3=%{__ON_OFF ssse3} \
	-DQT_FEATURE_statx=%{__ON_OFF statx} \
	-DQT_FEATURE_system_doubleconversion=ON \
	-DQT_FEATURE_system_freetype=ON \
	-DQT_FEATURE_system_harfbuzz=ON \
	-DQT_FEATURE_system_jpeg=ON \
	-DQT_FEATURE_system_libjpeg=ON \
	-DQT_FEATURE_system_libpng=ON \
	%{?with_openxr:-DQT_FEATURE_system_openxr=ON} \
	-DQT_FEATURE_system_pcre2=ON \
	-DQT_FEATURE_system_png=ON \
	-DQT_FEATURE_system_sqlite=ON \
	-DQT_FEATURE_system_zlib=ON \
	-DQT_FEATURE_tslib=%{__ON_OFF tslib} \
	-DQT_FEATURE_use_gold_linker=ON \
	-DQT_FEATURE_xcb=ON \
	-DQT_FEATURE_xcb_sm=ON \
	-DQT_FEATURE_xkbcommon=ON \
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

if [ -d examples ]; then
	mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
	cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}/
fi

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
