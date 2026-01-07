-- MySQL dump 10.13  Distrib 8.0.19, for Win64 (x86_64)
--
-- Host: 192.168.2.31    Database: blackbag
-- ------------------------------------------------------
-- Server version	8.4.5

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=185 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_general_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_tb_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_tb_user_id` FOREIGN KEY (`user_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_celery_beat_clockedschedule`
--

DROP TABLE IF EXISTS `django_celery_beat_clockedschedule`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_celery_beat_clockedschedule` (
  `id` int NOT NULL AUTO_INCREMENT,
  `clocked_time` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_celery_beat_crontabschedule`
--

DROP TABLE IF EXISTS `django_celery_beat_crontabschedule`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_celery_beat_crontabschedule` (
  `id` int NOT NULL AUTO_INCREMENT,
  `minute` varchar(240) COLLATE utf8mb4_general_ci NOT NULL,
  `hour` varchar(96) COLLATE utf8mb4_general_ci NOT NULL,
  `day_of_week` varchar(64) COLLATE utf8mb4_general_ci NOT NULL,
  `day_of_month` varchar(124) COLLATE utf8mb4_general_ci NOT NULL,
  `month_of_year` varchar(64) COLLATE utf8mb4_general_ci NOT NULL,
  `timezone` varchar(63) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_celery_beat_intervalschedule`
--

DROP TABLE IF EXISTS `django_celery_beat_intervalschedule`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_celery_beat_intervalschedule` (
  `id` int NOT NULL AUTO_INCREMENT,
  `every` int NOT NULL,
  `period` varchar(24) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_celery_beat_periodictask`
--

DROP TABLE IF EXISTS `django_celery_beat_periodictask`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_celery_beat_periodictask` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `task` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `args` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `kwargs` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `queue` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `exchange` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `routing_key` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `expires` datetime(6) DEFAULT NULL,
  `enabled` tinyint(1) NOT NULL,
  `last_run_at` datetime(6) DEFAULT NULL,
  `total_run_count` int unsigned NOT NULL,
  `date_changed` datetime(6) NOT NULL,
  `description` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `crontab_id` int DEFAULT NULL,
  `interval_id` int DEFAULT NULL,
  `solar_id` int DEFAULT NULL,
  `one_off` tinyint(1) NOT NULL,
  `start_time` datetime(6) DEFAULT NULL,
  `priority` int unsigned DEFAULT NULL,
  `headers` longtext COLLATE utf8mb4_general_ci NOT NULL DEFAULT (_utf8mb3'{}'),
  `clocked_id` int DEFAULT NULL,
  `expire_seconds` int unsigned DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  KEY `django_celery_beat_p_crontab_id_d3cba168_fk_django_ce` (`crontab_id`),
  KEY `django_celery_beat_p_interval_id_a8ca27da_fk_django_ce` (`interval_id`),
  KEY `django_celery_beat_p_solar_id_a87ce72c_fk_django_ce` (`solar_id`),
  KEY `django_celery_beat_p_clocked_id_47a69f82_fk_django_ce` (`clocked_id`),
  CONSTRAINT `django_celery_beat_p_clocked_id_47a69f82_fk_django_ce` FOREIGN KEY (`clocked_id`) REFERENCES `django_celery_beat_clockedschedule` (`id`),
  CONSTRAINT `django_celery_beat_p_crontab_id_d3cba168_fk_django_ce` FOREIGN KEY (`crontab_id`) REFERENCES `django_celery_beat_crontabschedule` (`id`),
  CONSTRAINT `django_celery_beat_p_interval_id_a8ca27da_fk_django_ce` FOREIGN KEY (`interval_id`) REFERENCES `django_celery_beat_intervalschedule` (`id`),
  CONSTRAINT `django_celery_beat_p_solar_id_a87ce72c_fk_django_ce` FOREIGN KEY (`solar_id`) REFERENCES `django_celery_beat_solarschedule` (`id`),
  CONSTRAINT `django_celery_beat_periodictask_chk_1` CHECK ((`total_run_count` >= 0)),
  CONSTRAINT `django_celery_beat_periodictask_chk_2` CHECK ((`priority` >= 0)),
  CONSTRAINT `django_celery_beat_periodictask_chk_3` CHECK ((`expire_seconds` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_celery_beat_periodictasks`
--

DROP TABLE IF EXISTS `django_celery_beat_periodictasks`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_celery_beat_periodictasks` (
  `ident` smallint NOT NULL,
  `last_update` datetime(6) NOT NULL,
  PRIMARY KEY (`ident`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_celery_beat_solarschedule`
--

DROP TABLE IF EXISTS `django_celery_beat_solarschedule`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_celery_beat_solarschedule` (
  `id` int NOT NULL AUTO_INCREMENT,
  `event` varchar(24) COLLATE utf8mb4_general_ci NOT NULL,
  `latitude` decimal(9,6) NOT NULL,
  `longitude` decimal(9,6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_celery_beat_solar_event_latitude_longitude_ba64999a_uniq` (`event`,`latitude`,`longitude`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=47 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=50 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_general_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_api`
--

DROP TABLE IF EXISTS `tb_api`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_api` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `method` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `headers` json NOT NULL,
  `json` json NOT NULL,
  `api_json_type` varchar(15) COLLATE utf8mb4_general_ci NOT NULL,
  `data` json NOT NULL,
  `params` json NOT NULL,
  `response` json NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `module_id` bigint NOT NULL,
  `service_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `body_type` int NOT NULL DEFAULT '1',
  `api_response_type` varchar(15) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'object',
  `status` int DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `tb_api_create_by_id_52da296c_fk_tb_user_id` (`create_by_id`),
  KEY `tb_api_module_id_4ed6da78_fk_tb_service_module_id` (`module_id`),
  KEY `tb_api_service_id_5acc3043_fk_tb_service_id` (`service_id`),
  KEY `tb_api_update_by_id_71dc0369_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_api_create_by_id_52da296c_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_api_module_id_4ed6da78_fk_tb_service_module_id` FOREIGN KEY (`module_id`) REFERENCES `tb_service_module` (`id`),
  CONSTRAINT `tb_api_service_id_5acc3043_fk_tb_service_id` FOREIGN KEY (`service_id`) REFERENCES `tb_service` (`id`),
  CONSTRAINT `tb_api_update_by_id_71dc0369_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=723 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_api_mock`
--

DROP TABLE IF EXISTS `tb_api_mock`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_api_mock` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `api_id` bigint NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL COMMENT 'mock名称',
  `desc` varchar(200) COLLATE utf8mb4_general_ci NOT NULL COMMENT 'mock描述',
  `is_delete` tinyint(1) NOT NULL,
  `is_enable` tinyint(1) NOT NULL DEFAULT '0' COMMENT '是否启用',
  `headers` json NOT NULL COMMENT '请求头',
  `json` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT 'json/application',
  `status_code` int NOT NULL DEFAULT '200' COMMENT 'mock响应状态码',
  `json_tree` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT 'json_tree',
  `body_type` int NOT NULL DEFAULT '1' COMMENT 'body类型',
  `response_type` int NOT NULL DEFAULT '2' COMMENT 'resbody类型',
  `api_json_type` varchar(15) COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'object' COMMENT 'json根类型',
  `api_response_type` varchar(15) COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'object' COMMENT 'response根类型',
  `data` json NOT NULL COMMENT 'form-data',
  `params` json NOT NULL COMMENT '查询参数',
  `response` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT '数据返回体',
  `response_tree` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT '数据返回体',
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `timeout` int DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `tb_api_mock_api_id_8d3e3e6f_fk_tb_api_id` (`api_id`),
  KEY `tb_api_mock_create_by_id_52da296c_fk_tb_user_id` (`create_by_id`),
  KEY `tb_api_mock_update_by_id_71dc0369_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_api_mock_api_id_8d3e3e6f_fk_tb_api_id` FOREIGN KEY (`api_id`) REFERENCES `tb_api` (`id`),
  CONSTRAINT `tb_api_mock_create_by_id_52da296c_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_api_mock_update_by_id_71dc0369_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_case`
--

DROP TABLE IF EXISTS `tb_case`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_case` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `type` int NOT NULL DEFAULT '1',
  `params` json NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `module_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `recent_test_result` int DEFAULT '4',
  `data` json DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `case_name_unique` (`name`),
  KEY `tb_case_update_by_id_11b806c8_fk_tb_user_id` (`update_by_id`),
  KEY `tb_case_create_by_id_4e62dca3_fk_tb_user_id` (`create_by_id`),
  KEY `tb_case_module_id_4aadf40d_fk_tb_module_id` (`module_id`),
  KEY `tb_case_project_id_b5c22758_fk_tb_project_id` (`project_id`),
  CONSTRAINT `tb_case_create_by_id_4e62dca3_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_case_module_id_4aadf40d_fk_tb_module_id` FOREIGN KEY (`module_id`) REFERENCES `tb_module` (`id`),
  CONSTRAINT `tb_case_project_id_b5c22758_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_case_update_by_id_11b806c8_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=141 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_case_run_log`
--

DROP TABLE IF EXISTS `tb_case_run_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_case_run_log` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `logs` json NOT NULL,
  `result` int NOT NULL,
  `time` double NOT NULL,
  `case_id` bigint NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL,
  `report_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `case_name` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_case_run_log_case_id_a0ddccbb_fk_tb_case_id` (`case_id`),
  KEY `tb_case_run_log_create_by_id_eeb5cf31_fk_tb_user_id` (`create_by_id`),
  KEY `tb_case_run_log_env_id_6b017d2b_fk_tb_env_id` (`env_id`),
  KEY `tb_case_run_log_report_id_643635eb_fk_tb_report_id` (`report_id`),
  KEY `tb_case_run_log_update_by_id_27f91662_fk_tb_user_id` (`update_by_id`),
  KEY `tb_case_run_log_create_time_IDX` (`create_time`) USING BTREE,
  CONSTRAINT `tb_case_run_log_case_id_a0ddccbb_fk_tb_case_id` FOREIGN KEY (`case_id`) REFERENCES `tb_case` (`id`),
  CONSTRAINT `tb_case_run_log_create_by_id_eeb5cf31_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_case_run_log_env_id_6b017d2b_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_case_run_log_report_id_643635eb_fk_tb_report_id` FOREIGN KEY (`report_id`) REFERENCES `tb_report` (`id`),
  CONSTRAINT `tb_case_run_log_update_by_id_27f91662_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8054 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_case_steps`
--

DROP TABLE IF EXISTS `tb_case_steps`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_case_steps` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `step_index` int NOT NULL,
  `step_params` json NOT NULL,
  `case_id` bigint NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `step_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `parent_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_case_steps_case_id_c5ca53e6_fk_tb_case_id` (`case_id`),
  KEY `tb_case_steps_create_by_id_389a8984_fk_tb_user_id` (`create_by_id`),
  KEY `tb_case_steps_update_by_id_ba8605cf_fk_tb_user_id` (`update_by_id`),
  KEY `tb_case_steps_step_id_IDX` (`step_id`,`is_delete`,`case_id`) USING BTREE,
  CONSTRAINT `tb_case_steps_case_id_c5ca53e6_fk_tb_case_id` FOREIGN KEY (`case_id`) REFERENCES `tb_case` (`id`),
  CONSTRAINT `tb_case_steps_create_by_id_389a8984_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_case_steps_step_id_d36c2e49_fk_tb_step_id` FOREIGN KEY (`step_id`) REFERENCES `tb_step` (`id`),
  CONSTRAINT `tb_case_steps_update_by_id_ba8605cf_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=459 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_case_tag`
--

DROP TABLE IF EXISTS `tb_case_tag`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_case_tag` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `case_id` bigint NOT NULL,
  `tag_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `tb_case_tag_case_id_tag_id_c2547f9f_uniq` (`case_id`,`tag_id`),
  KEY `tb_case_tag_tag_id_1f4667e6_fk_tb_tag_id` (`tag_id`),
  CONSTRAINT `tb_case_tag_case_id_3fe26ff6_fk_tb_case_id` FOREIGN KEY (`case_id`) REFERENCES `tb_case` (`id`),
  CONSTRAINT `tb_case_tag_tag_id_1f4667e6_fk_tb_tag_id` FOREIGN KEY (`tag_id`) REFERENCES `tb_tag` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=208 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_cookies`
--

DROP TABLE IF EXISTS `tb_cookies`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_cookies` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `type` int NOT NULL,
  `is_all_run` tinyint(1) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `value` json NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `plant_id` bigint NOT NULL,
  `project_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_cookies_create_by_id_3ad9d6ec_fk_tb_user_id` (`create_by_id`),
  KEY `tb_cookies_plant_id_fbf92949_fk_tb_plant_id` (`plant_id`),
  KEY `tb_cookies_project_id_70f1663d_fk_tb_project_id` (`project_id`),
  KEY `tb_cookies_update_by_id_b035929d_fk_tb_user_id` (`update_by_id`),
  KEY `tb_cookies_env_id_b035928d_fk_tb_env_id` (`env_id`),
  CONSTRAINT `tb_cookies_create_by_id_3ad9d6ec_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_cookies_env_id_b035928d_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_cookies_plant_id_fbf92949_fk_tb_plant_id` FOREIGN KEY (`plant_id`) REFERENCES `tb_plant` (`id`),
  CONSTRAINT `tb_cookies_project_id_70f1663d_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_cookies_update_by_id_b035929d_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_crontab_task`
--

DROP TABLE IF EXISTS `tb_crontab_task`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_crontab_task` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `desc` longtext COLLATE utf8mb4_general_ci,
  `crontab` varchar(256) COLLATE utf8mb4_general_ci NOT NULL,
  `enabled` tinyint(1) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL,
  `periodic_task_id` int DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `suite_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `is_async` tinyint NOT NULL,
  `count` int DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `periodic_task_id` (`periodic_task_id`),
  KEY `tb_crontab_task_create_by_id_93e346b7_fk_tb_user_id` (`create_by_id`),
  KEY `tb_crontab_task_env_id_18d0a623_fk_tb_env_id` (`env_id`),
  KEY `tb_crontab_task_project_id_8ca8e16a_fk_tb_project_id` (`project_id`),
  KEY `tb_crontab_task_suite_id_532f1234_fk_tb_suite_id` (`suite_id`),
  KEY `tb_crontab_task_update_by_id_193ca643_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_crontab_task_create_by_id_93e346b7_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_crontab_task_env_id_18d0a623_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_crontab_task_periodic_task_id_7a11b50d_fk_django_ce` FOREIGN KEY (`periodic_task_id`) REFERENCES `django_celery_beat_periodictask` (`id`),
  CONSTRAINT `tb_crontab_task_project_id_8ca8e16a_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_crontab_task_suite_id_532f1234_fk_tb_suite_id` FOREIGN KEY (`suite_id`) REFERENCES `tb_suite` (`id`),
  CONSTRAINT `tb_crontab_task_update_by_id_193ca643_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_db`
--

DROP TABLE IF EXISTS `tb_db`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_db` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_db_create_by_id_c09f4d2d_fk_tb_user_id` (`create_by_id`),
  KEY `tb_db_project_id_279bcd40_fk_tb_project_id` (`project_id`),
  KEY `tb_db_update_by_id_220037eb_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_db_create_by_id_c09f4d2d_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_db_project_id_279bcd40_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_db_update_by_id_220037eb_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_element`
--

DROP TABLE IF EXISTS `tb_element`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_element` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `module_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `android` json NOT NULL DEFAULT (_utf8mb3'[]'),
  `ios` json NOT NULL DEFAULT (_utf8mb3'[]'),
  `web` json NOT NULL DEFAULT (_utf8mb3'[]'),
  PRIMARY KEY (`id`),
  KEY `tb_element_create_by_id_8148f6de_fk_tb_user_id` (`create_by_id`),
  KEY `tb_element_page_id_3886a50c_fk_tb_page_id` (`module_id`),
  KEY `tb_element_project_id_cf5175eb_fk_tb_project_id` (`project_id`),
  KEY `tb_element_update_by_id_780262ab_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_element_create_by_id_8148f6de_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_element_module_id` FOREIGN KEY (`id`) REFERENCES `tb_module` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_element_project_id_cf5175eb_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_element_update_by_id_780262ab_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env`
--

DROP TABLE IF EXISTS `tb_env`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `setup` longtext COLLATE utf8mb4_general_ci,
  `teardown` longtext COLLATE utf8mb4_general_ci,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  KEY `tb_env_project_id_c489fa6e_fk_tb_project_id` (`project_id`),
  KEY `tb_env_update_by_id_8f01cafb_fk_tb_user_id` (`update_by_id`),
  KEY `tb_env_create_by_id_14cb79fe_fk_tb_user_id` (`create_by_id`),
  CONSTRAINT `tb_env_create_by_id_14cb79fe_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_project_id_c489fa6e_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_env_update_by_id_8f01cafb_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env_app_executor`
--

DROP TABLE IF EXISTS `tb_env_app_executor`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env_app_executor` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `platform_name` int NOT NULL,
  `status` int NOT NULL,
  `platform_version` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `device_name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `hub_url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `node_url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `device_name` (`device_name`),
  KEY `tb_env_app_executor_create_by_id_11446c19_fk_tb_user_id` (`create_by_id`),
  KEY `tb_env_app_executor_project_id_0f232504_fk_tb_project_id` (`project_id`),
  KEY `tb_env_app_executor_update_by_id_410a27c2_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_env_app_executor_create_by_id_11446c19_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_app_executor_project_id_0f232504_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_env_app_executor_update_by_id_410a27c2_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env_db`
--

DROP TABLE IF EXISTS `tb_env_db`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env_db` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `host` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `username` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `password` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `port` int NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `type` int NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `db_id` bigint NOT NULL,
  `env_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_env_db_create_by_id_9fc5aaaf_fk_tb_user_id` (`create_by_id`),
  KEY `tb_env_db_db_id_ba323686_fk_tb_db_id` (`db_id`),
  KEY `tb_env_db_env_id_8cb52644_fk_tb_env_id` (`env_id`),
  KEY `tb_env_db_update_by_id_7ba09d3f_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_env_db_create_by_id_9fc5aaaf_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_db_db_id_ba323686_fk_tb_db_id` FOREIGN KEY (`db_id`) REFERENCES `tb_db` (`id`),
  CONSTRAINT `tb_env_db_env_id_8cb52644_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_env_db_update_by_id_7ba09d3f_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env_params`
--

DROP TABLE IF EXISTS `tb_env_params`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env_params` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `value` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `remark` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_env_params_create_by_id_08975686_fk_tb_user_id` (`create_by_id`),
  KEY `tb_env_params_env_id_6b32afca_fk_tb_env_id` (`env_id`),
  KEY `tb_env_params_project_id_e111c2d9_fk_tb_project_id` (`project_id`),
  KEY `tb_env_params_update_by_id_55997a93_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_env_params_create_by_id_08975686_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_params_env_id_6b32afca_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_env_params_project_id_e111c2d9_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_env_params_update_by_id_55997a93_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env_plant`
--

DROP TABLE IF EXISTS `tb_env_plant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env_plant` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `type` int NOT NULL,
  `host` varchar(200) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `package` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `activity` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL,
  `plant_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_env_plant_create_by_id_51b65d72_fk_tb_user_id` (`create_by_id`),
  KEY `tb_env_plant_env_id_720a982c_fk_tb_env_id` (`env_id`),
  KEY `tb_env_plant_plant_id_d3c1189a_fk_tb_plant_id` (`plant_id`),
  KEY `tb_env_plant_update_by_id_a545297b_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_env_plant_create_by_id_51b65d72_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_plant_env_id_720a982c_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_env_plant_plant_id_d3c1189a_fk_tb_plant_id` FOREIGN KEY (`plant_id`) REFERENCES `tb_plant` (`id`),
  CONSTRAINT `tb_env_plant_update_by_id_a545297b_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env_service`
--

DROP TABLE IF EXISTS `tb_env_service`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env_service` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL,
  `service_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `plant_id` bigint DEFAULT NULL,
  `host_rules` json DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_env_service_create_by_id_4d64ffa3_fk_tb_user_id` (`create_by_id`),
  KEY `tb_env_service_env_id_20739479_fk_tb_env_id` (`env_id`),
  KEY `tb_env_service_service_id_553602d6_fk_tb_service_id` (`service_id`),
  KEY `tb_env_service_update_by_id_2d3ee970_fk_tb_user_id` (`update_by_id`),
  KEY `tb_env_service_plant_id_2d3ee980_fk_tb_plant_id` (`plant_id`),
  CONSTRAINT `tb_env_service_create_by_id_4d64ffa3_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_service_env_id_20739479_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_env_service_plant_id_2d3ee980_fk_tb_plant_id` FOREIGN KEY (`plant_id`) REFERENCES `tb_plant` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_env_service_service_id_553602d6_fk_tb_service_id` FOREIGN KEY (`service_id`) REFERENCES `tb_service` (`id`),
  CONSTRAINT `tb_env_service_update_by_id_2d3ee970_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_env_web_executor`
--

DROP TABLE IF EXISTS `tb_env_web_executor`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_env_web_executor` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `status` int NOT NULL,
  `url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `vnc_url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `type` int NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_env_web_executor_create_by_id_b27c0f26_fk_tb_user_id` (`create_by_id`),
  KEY `tb_env_web_executor_project_id_5f416a13_fk_tb_project_id` (`project_id`),
  KEY `tb_env_web_executor_update_by_id_09e2a377_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_env_web_executor_create_by_id_b27c0f26_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_env_web_executor_project_id_5f416a13_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_env_web_executor_update_by_id_09e2a377_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_file`
--

DROP TABLE IF EXISTS `tb_file`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_file` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `project_id` bigint NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL COMMENT '文件名称',
  `desc` varchar(300) COLLATE utf8mb4_general_ci NOT NULL COMMENT '文件描述',
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `is_delete` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_file_project_id_8d4d3e6f_fk_tb_project_id` (`project_id`),
  KEY `tb_file_create_by_id_52da296c_fk_tb_user_id` (`create_by_id`),
  KEY `tb_file_update_by_id_71dc0369_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_file_create_by_id_52da296c_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_file_project_id_8d4d3e6f_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_file_update_by_id_71dc0369_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_group`
--

DROP TABLE IF EXISTS `tb_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_group` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `sort` int NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_group_create_by_id_9b6a10b1_fk_tb_user_id` (`create_by_id`),
  KEY `tb_group_update_by_id_1b410bec_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_group_create_by_id_9b6a10b1_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_group_update_by_id_1b410bec_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_headers`
--

DROP TABLE IF EXISTS `tb_headers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_headers` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `is_all_run` tinyint(1) NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `value` json NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint DEFAULT NULL,
  `plant_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `env_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_headers_create_by_id_05f1cdf2_fk_tb_user_id` (`create_by_id`),
  KEY `tb_headers_project_id_e09a4c6f_fk_tb_project_id` (`project_id`),
  KEY `tb_headers_update_by_id_54d44f21_fk_tb_user_id` (`update_by_id`),
  KEY `tb_headers_env_id_54d44f21_fk_tb_env_id` (`env_id`),
  KEY `tb_headers_plant_id_52f5ceb3_fk_tb_plant_id` (`plant_id`),
  CONSTRAINT `tb_headers_create_by_id_05f1cdf2_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_headers_env_id_54d44f21_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_headers_plant_id_52f5ceb3_fk_tb_plant_id` FOREIGN KEY (`plant_id`) REFERENCES `tb_plant` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_headers_project_id_e09a4c6f_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_headers_update_by_id_54d44f21_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_locust_report`
--

DROP TABLE IF EXISTS `tb_locust_report`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_locust_report` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `project_id` bigint NOT NULL,
  `env_id` bigint NOT NULL,
  `case_id` bigint NOT NULL,
  `user_id` bigint NOT NULL,
  `is_delete` tinyint(1) NOT NULL,
  `max_user` int NOT NULL DEFAULT '1' COMMENT '并发用户数',
  `cpu` double NOT NULL DEFAULT '0',
  `memory` double NOT NULL DEFAULT '0',
  `rate` int NOT NULL DEFAULT '1' COMMENT '每秒启用用户数',
  `duration` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL DEFAULT '60' COMMENT '压测时间',
  `requests_statistics` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT '请求数据',
  `failures_statistics` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT '失败数据',
  `exceptions_statistics` json NOT NULL COMMENT '异常数据',
  `response_time_statistics` json NOT NULL COMMENT '响应时间数据',
  `history` json NOT NULL DEFAULT (_utf8mb4'[]') COMMENT '时间数据统计',
  `start_time` datetime(6) DEFAULT NULL,
  `end_time` datetime(6) DEFAULT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `test_process` int DEFAULT '2',
  PRIMARY KEY (`id`),
  KEY `tb_locust_report_project_id_8d4d3e6f_fk_tb_project_id` (`project_id`),
  KEY `tb_locust_report_env_id_8d8f3e6f_fk_tb_env_id` (`env_id`),
  KEY `tb_locust_report_case_id_8d5a3e6f_fk_tb_case_id` (`case_id`),
  KEY `tb_locust_report_user_id_8d9f3e6f_fk_tb_user_id` (`user_id`),
  KEY `tb_locust_report_create_by_id_52da296c_fk_tb_user_id` (`create_by_id`),
  KEY `tb_locust_report_update_by_id_71dc0369_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_locust_report_case_id_8d5a3e6f_fk_tb_case_id` FOREIGN KEY (`case_id`) REFERENCES `tb_case` (`id`),
  CONSTRAINT `tb_locust_report_create_by_id_52da296c_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_locust_report_env_id_8d8f3e6f_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`),
  CONSTRAINT `tb_locust_report_project_id_8d4d3e6f_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_locust_report_update_by_id_71dc0369_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_locust_report_user_id_8d9f3e6f_fk_tb_user_id` FOREIGN KEY (`user_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=418 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_module`
--

DROP TABLE IF EXISTS `tb_module`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_module` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `parent_id` bigint DEFAULT NULL,
  `plant_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_module_plant_id_73c899f2_fk_tb_plant_id` (`plant_id`),
  KEY `tb_module_project_id_1267ec83_fk_tb_project_id` (`project_id`),
  KEY `tb_module_update_by_id_098f59c0_fk_tb_user_id` (`update_by_id`),
  KEY `tb_module_create_by_id_03ec76fc_fk_tb_user_id` (`create_by_id`),
  KEY `tb_module_parent_id_e10d8b17_fk_tb_module_id` (`parent_id`),
  CONSTRAINT `tb_module_create_by_id_03ec76fc_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_module_parent_id_e10d8b17_fk_tb_module_id` FOREIGN KEY (`parent_id`) REFERENCES `tb_module` (`id`),
  CONSTRAINT `tb_module_plant_id_73c899f2_fk_tb_plant_id` FOREIGN KEY (`plant_id`) REFERENCES `tb_plant` (`id`),
  CONSTRAINT `tb_module_project_id_1267ec83_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_module_update_by_id_098f59c0_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=57 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_navigation`
--

DROP TABLE IF EXISTS `tb_navigation`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_navigation` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `color` varchar(30) COLLATE utf8mb4_general_ci NOT NULL,
  `icon_url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `group_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_navigation_create_by_id_0c78b2e2_fk_tb_user_id` (`create_by_id`),
  KEY `tb_navigation_group_id_9f709b8c_fk_tb_group_id` (`group_id`),
  KEY `tb_navigation_update_by_id_8e1af429_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_navigation_create_by_id_0c78b2e2_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_navigation_group_id_9f709b8c_fk_tb_group_id` FOREIGN KEY (`group_id`) REFERENCES `tb_group` (`id`),
  CONSTRAINT `tb_navigation_update_by_id_8e1af429_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=30 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_page`
--

DROP TABLE IF EXISTS `tb_page`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_page` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `url` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `module_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_page_create_by_id_95b74e2e_fk_tb_user_id` (`create_by_id`),
  KEY `tb_page_module_id_3896bf19_fk_tb_module_id` (`module_id`),
  KEY `tb_page_project_id_541e4cbc_fk_tb_project_id` (`project_id`),
  KEY `tb_page_update_by_id_90d6ce0a_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_page_create_by_id_95b74e2e_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_page_module_id_3896bf19_fk_tb_module_id` FOREIGN KEY (`module_id`) REFERENCES `tb_module` (`id`),
  CONSTRAINT `tb_page_project_id_541e4cbc_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_page_update_by_id_90d6ce0a_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_permission`
--

DROP TABLE IF EXISTS `tb_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_permission` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `level` int NOT NULL,
  `parent` int NOT NULL,
  `path` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `icon` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_permission_create_by_id_69bd0486_fk_tb_user_id` (`create_by_id`),
  KEY `tb_permission_update_by_id_aa8a458d_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_permission_create_by_id_69bd0486_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_permission_update_by_id_aa8a458d_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=65 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_plant`
--

DROP TABLE IF EXISTS `tb_plant`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_plant` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `type` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_plant_create_by_id_837fb99a_fk_tb_user_id` (`create_by_id`),
  KEY `tb_plant_project_id_a4d549b2_fk_tb_project_id` (`project_id`),
  KEY `tb_plant_update_by_id_ed07cb8c_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_plant_create_by_id_837fb99a_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_plant_project_id_a4d549b2_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_plant_update_by_id_ed07cb8c_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_project`
--

DROP TABLE IF EXISTS `tb_project`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_project` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `desc` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `msg_push_type` int NOT NULL,
  `url` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_project_create_by_id_7d44317e_fk_tb_user_id` (`create_by_id`),
  KEY `tb_project_update_by_id_360c3418_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_project_create_by_id_7d44317e_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_project_update_by_id_360c3418_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_project_appeal`
--

DROP TABLE IF EXISTS `tb_project_appeal`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_project_appeal` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `status` tinyint(1) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_project_appeal_create_by_id_2fc87080_fk_tb_user_id` (`create_by_id`),
  KEY `tb_project_appeal_project_id_e200249d_fk_tb_project_id` (`project_id`),
  KEY `tb_project_appeal_update_by_id_6a654173_fk_tb_user_id` (`update_by_id`),
  KEY `tb_project_appeal_user_id_c549f534_fk_tb_user_id` (`user_id`),
  CONSTRAINT `tb_project_appeal_create_by_id_2fc87080_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_project_appeal_project_id_e200249d_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_project_appeal_update_by_id_6a654173_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_project_appeal_user_id_c549f534_fk_tb_user_id` FOREIGN KEY (`user_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_project_user`
--

DROP TABLE IF EXISTS `tb_project_user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_project_user` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `project_id` bigint NOT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `tb_project_user_project_id_user_id_1779d878_uniq` (`project_id`,`user_id`),
  KEY `tb_project_user_user_id_93efac8f_fk_tb_user_id` (`user_id`),
  CONSTRAINT `tb_project_user_project_id_30f18721_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_project_user_user_id_93efac8f_fk_tb_user_id` FOREIGN KEY (`user_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_python`
--

DROP TABLE IF EXISTS `tb_python`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_python` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `desc` varchar(300) COLLATE utf8mb4_general_ci NOT NULL,
  `package` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `script` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `module_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  KEY `tb_python_create_by_id_575559fb_fk_tb_user_id` (`create_by_id`),
  KEY `tb_python_module_id_ab5b0e8b_fk_tb_module_id` (`module_id`),
  KEY `tb_python_project_id_d2b2fd36_fk_tb_project_id` (`project_id`),
  KEY `tb_python_update_by_id_75f7b854_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_python_create_by_id_575559fb_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_python_module_id_ab5b0e8b_fk_tb_module_id` FOREIGN KEY (`module_id`) REFERENCES `tb_module` (`id`),
  CONSTRAINT `tb_python_project_id_d2b2fd36_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_python_update_by_id_75f7b854_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_report`
--

DROP TABLE IF EXISTS `tb_report`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_report` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `all_case_number` int NOT NULL,
  `success_case_number` int NOT NULL,
  `error_case_number` int NOT NULL,
  `fail_case_number` int NOT NULL,
  `detail` json NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `suite_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `env_id` bigint NOT NULL DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `tb_report_create_by_id_0cc30967_fk_tb_user_id` (`create_by_id`),
  KEY `tb_report_project_id_6335109d_fk_tb_project_id` (`project_id`),
  KEY `tb_report_suite_id_0e95ee8e_fk_tb_suite_id` (`suite_id`),
  KEY `tb_report_update_by_id_e3ba799a_fk_tb_user_id` (`update_by_id`),
  KEY `tb_report_env_id_0cc30988_fk_tb_env_id` (`env_id`),
  CONSTRAINT `tb_report_create_by_id_0cc30967_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_report_env_id_0cc30988_fk_tb_env_id` FOREIGN KEY (`env_id`) REFERENCES `tb_env` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_report_project_id_6335109d_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_report_suite_id_0e95ee8e_fk_tb_suite_id` FOREIGN KEY (`suite_id`) REFERENCES `tb_suite` (`id`),
  CONSTRAINT `tb_report_update_by_id_e3ba799a_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=121 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_role`
--

DROP TABLE IF EXISTS `tb_role`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_role` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  KEY `tb_role_update_by_id_dd6849e0_fk_tb_user_id` (`update_by_id`),
  KEY `tb_role_create_by_id_348dfcbe_fk_tb_user_id` (`create_by_id`),
  CONSTRAINT `tb_role_create_by_id_348dfcbe_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_role_update_by_id_dd6849e0_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_role_permission`
--

DROP TABLE IF EXISTS `tb_role_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_role_permission` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `has_permission` tinyint(1) NOT NULL,
  `has_read_permission` tinyint(1) NOT NULL,
  `has_edit_permission` tinyint(1) NOT NULL,
  `has_add_permission` tinyint(1) NOT NULL,
  `has_delete_permission` tinyint(1) NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `permission_id` bigint NOT NULL,
  `role_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_role_permission_create_by_id_0d6f8ebe_fk_tb_user_id` (`create_by_id`),
  KEY `tb_role_permission_permission_id_fd66342d_fk_tb_permission_id` (`permission_id`),
  KEY `tb_role_permission_role_id_f55407ee_fk_tb_role_id` (`role_id`),
  KEY `tb_role_permission_update_by_id_b32d15a6_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_role_permission_create_by_id_0d6f8ebe_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_role_permission_permission_id_fd66342d_fk_tb_permission_id` FOREIGN KEY (`permission_id`) REFERENCES `tb_permission` (`id`),
  CONSTRAINT `tb_role_permission_role_id_f55407ee_fk_tb_role_id` FOREIGN KEY (`role_id`) REFERENCES `tb_role` (`id`),
  CONSTRAINT `tb_role_permission_update_by_id_b32d15a6_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=299 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_script_enum`
--

DROP TABLE IF EXISTS `tb_script_enum`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_script_enum` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `desc` varchar(300) COLLATE utf8mb4_general_ci NOT NULL,
  `value` json NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `module_id` bigint NOT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `tb_script_enum_un` (`name`),
  KEY `tb_script_enum_create_by_id_78e45c5d_fk_tb_user_id` (`create_by_id`),
  KEY `tb_script_enum_module_id_342ce15e_fk_tb_module_id` (`module_id`),
  KEY `tb_script_enum_project_id_c9c5ec17_fk_tb_project_id` (`project_id`),
  KEY `tb_script_enum_update_by_id_d1fe30d4_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_script_enum_create_by_id_78e45c5d_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_script_enum_module_id_342ce15e_fk_tb_module_id` FOREIGN KEY (`module_id`) REFERENCES `tb_module` (`id`),
  CONSTRAINT `tb_script_enum_project_id_c9c5ec17_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_script_enum_update_by_id_d1fe30d4_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_service`
--

DROP TABLE IF EXISTS `tb_service`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_service` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint DEFAULT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_service_create_by_id_f2b26bae_fk_tb_user_id` (`create_by_id`),
  KEY `tb_service_project_id_fd493373_fk_tb_project_id` (`project_id`),
  KEY `tb_service_update_by_id_a653303b_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_service_create_by_id_f2b26bae_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_service_project_id_fd493373_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_service_update_by_id_a653303b_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_service_module`
--

DROP TABLE IF EXISTS `tb_service_module`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_service_module` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `parent_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `service_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_service_module_create_by_id_2bc59bd8_fk_tb_user_id` (`create_by_id`),
  KEY `tb_service_module_parent_id_21615ca7_fk_tb_service_module_id` (`parent_id`),
  KEY `tb_service_module_project_id_d2283735_fk_tb_project_id` (`project_id`),
  KEY `tb_service_module_service_id_fbcc0ba1_fk_tb_service_id` (`service_id`),
  KEY `tb_service_module_update_by_id_de20d3f5_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_service_module_create_by_id_2bc59bd8_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_service_module_parent_id_21615ca7_fk_tb_service_module_id` FOREIGN KEY (`parent_id`) REFERENCES `tb_service_module` (`id`),
  CONSTRAINT `tb_service_module_project_id_d2283735_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_service_module_service_id_fbcc0ba1_fk_tb_service_id` FOREIGN KEY (`service_id`) REFERENCES `tb_service` (`id`),
  CONSTRAINT `tb_service_module_update_by_id_de20d3f5_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=190 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_step`
--

DROP TABLE IF EXISTS `tb_step`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_step` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `desc` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `step_active_tab` varchar(30) COLLATE utf8mb4_general_ci NOT NULL,
  `is_run` tinyint(1) NOT NULL,
  `fail_is_continue` tinyint(1) NOT NULL,
  `type` int NOT NULL,
  `timeout` int NOT NULL,
  `com_step_type` int NOT NULL,
  `keyword` varchar(25) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `api_method` varchar(10) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `api_uri` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `api_headers` json NOT NULL,
  `common_headers` tinyint(1) NOT NULL,
  `api_json_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `json_body_deal` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `api_json` json NOT NULL,
  `api_json_tree` json NOT NULL,
  `api_data` json NOT NULL,
  `data_body_deal` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `api_response` json NOT NULL,
  `api_response_tree` json NOT NULL,
  `api_response_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `response_body_deal` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `api_params` json NOT NULL,
  `check` json NOT NULL,
  `run_params` json NOT NULL,
  `loop` json NOT NULL,
  `until` json NOT NULL,
  `setup` longtext COLLATE utf8mb4_general_ci,
  `script` longtext COLLATE utf8mb4_general_ci,
  `teardown` longtext COLLATE utf8mb4_general_ci,
  `func_params` json NOT NULL,
  `api_service_id` bigint DEFAULT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `database_name_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `body_type` int NOT NULL DEFAULT '1',
  `plant_id` bigint DEFAULT NULL,
  `is_check` tinyint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_step_api_service_id_c2891802_fk_tb_service_id` (`api_service_id`),
  KEY `tb_step_create_by_id_50ec552b_fk_tb_user_id` (`create_by_id`),
  KEY `tb_step_database_name_id_546439a6_fk_tb_db_id` (`database_name_id`),
  KEY `tb_step_project_id_8d090d07_fk_tb_project_id` (`project_id`),
  KEY `tb_step_update_by_id_225592ce_fk_tb_user_id` (`update_by_id`),
  KEY `tb_step_plant_id_8d097d09_fk_tb_plant_id` (`plant_id`),
  KEY `tb_step_keyword_IDX` (`keyword`,`type`,`is_delete`) USING BTREE,
  KEY `tb_step_keyword_com_IDX` (`keyword`,`type`,`com_step_type`,`is_delete`) USING BTREE,
  CONSTRAINT `tb_step_api_service_id_c2891802_fk_tb_service_id` FOREIGN KEY (`api_service_id`) REFERENCES `tb_service` (`id`),
  CONSTRAINT `tb_step_create_by_id_50ec552b_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_step_database_name_id_546439a6_fk_tb_db_id` FOREIGN KEY (`database_name_id`) REFERENCES `tb_db` (`id`),
  CONSTRAINT `tb_step_plant_id_8d097d09_fk_tb_plant_id` FOREIGN KEY (`plant_id`) REFERENCES `tb_plant` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `tb_step_project_id_8d090d07_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_step_update_by_id_225592ce_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=432 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_suite`
--

DROP TABLE IF EXISTS `tb_suite`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_suite` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `rerun_times` int NOT NULL,
  `conditions` json NOT NULL,
  `app_executor_id` bigint DEFAULT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  `web_executor_id` bigint DEFAULT NULL,
  `type` int NOT NULL DEFAULT '1',
  `push_msg` tinyint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_suite_app_executor_id_67d2352f_fk_tb_env_app_executor_id` (`app_executor_id`),
  KEY `tb_suite_create_by_id_c9a1585a_fk_tb_user_id` (`create_by_id`),
  KEY `tb_suite_project_id_d2fb0104_fk_tb_project_id` (`project_id`),
  KEY `tb_suite_update_by_id_51357653_fk_tb_user_id` (`update_by_id`),
  KEY `tb_suite_web_executor_id_2b766a71_fk_tb_env_web_executor_id` (`web_executor_id`),
  CONSTRAINT `tb_suite_app_executor_id_67d2352f_fk_tb_env_app_executor_id` FOREIGN KEY (`app_executor_id`) REFERENCES `tb_env_app_executor` (`id`),
  CONSTRAINT `tb_suite_create_by_id_c9a1585a_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_suite_project_id_d2fb0104_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_suite_update_by_id_51357653_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_suite_web_executor_id_2b766a71_fk_tb_env_web_executor_id` FOREIGN KEY (`web_executor_id`) REFERENCES `tb_env_web_executor` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_tag`
--

DROP TABLE IF EXISTS `tb_tag`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_tag` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `name` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tb_tag_create_by_id_4b9eaf2f_fk_tb_user_id` (`create_by_id`),
  KEY `tb_tag_project_id_0ac8e5da_fk_tb_project_id` (`project_id`),
  KEY `tb_tag_update_by_id_da0ac8fe_fk_tb_user_id` (`update_by_id`),
  CONSTRAINT `tb_tag_create_by_id_4b9eaf2f_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_tag_project_id_0ac8e5da_fk_tb_project_id` FOREIGN KEY (`project_id`) REFERENCES `tb_project` (`id`),
  CONSTRAINT `tb_tag_update_by_id_da0ac8fe_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_user`
--

DROP TABLE IF EXISTS `tb_user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_user` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `password` varchar(128) COLLATE utf8mb4_general_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `first_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `last_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `is_delete` tinyint(1) NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_general_ci NOT NULL,
  `menu_background_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `menu_text_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `active_text_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `tag_background_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `el_tag_background_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `tag_text_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `height_tag_background_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `body_background_color` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `create_by_id` bigint DEFAULT NULL,
  `role_id` bigint NOT NULL,
  `update_by_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`),
  KEY `tb_user_role_id_9cdf2f3f_fk_tb_role_id` (`role_id`),
  KEY `tb_user_update_by_id_37330ebb_fk_tb_user_id` (`update_by_id`),
  KEY `tb_user_create_by_id_2001c0bc_fk_tb_user_id` (`create_by_id`),
  CONSTRAINT `tb_user_create_by_id_2001c0bc_fk_tb_user_id` FOREIGN KEY (`create_by_id`) REFERENCES `tb_user` (`id`),
  CONSTRAINT `tb_user_role_id_9cdf2f3f_fk_tb_role_id` FOREIGN KEY (`role_id`) REFERENCES `tb_role` (`id`),
  CONSTRAINT `tb_user_update_by_id_37330ebb_fk_tb_user_id` FOREIGN KEY (`update_by_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_user_groups`
--

DROP TABLE IF EXISTS `tb_user_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `tb_user_groups_user_id_group_id_adb62351_uniq` (`user_id`,`group_id`),
  KEY `tb_user_groups_group_id_3d826fde_fk_auth_group_id` (`group_id`),
  CONSTRAINT `tb_user_groups_group_id_3d826fde_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `tb_user_groups_user_id_162ae03c_fk_tb_user_id` FOREIGN KEY (`user_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `tb_user_user_permissions`
--

DROP TABLE IF EXISTS `tb_user_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tb_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `tb_user_user_permissions_user_id_permission_id_fb1d58db_uniq` (`user_id`,`permission_id`),
  KEY `tb_user_user_permiss_permission_id_83890c0b_fk_auth_perm` (`permission_id`),
  CONSTRAINT `tb_user_user_permiss_permission_id_83890c0b_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `tb_user_user_permissions_user_id_1b639637_fk_tb_user_id` FOREIGN KEY (`user_id`) REFERENCES `tb_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping routines for database 'blackbag'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-01-07 17:55:35
